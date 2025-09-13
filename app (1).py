import streamlit as st


def generate_geometric_sequence(first_term, common_ratio, num_terms):
    """
    Generate a geometric sequence given the first term, common ratio, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_ratio (float): The common ratio between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: A list containing the geometric sequence
    """
    sequence = []
    for i in range(num_terms):
        term = first_term * (common_ratio**i)
        sequence.append(term)
    return sequence


def main():
    # Set page title and header
    st.title("Geometric Sequence Generator")
    st.markdown(
        "Generate a geometric sequence by providing the first term, common ratio, and number of terms."
    )

    # Create input fields in columns for better layout
    col1, col2, col3 = st.columns(3)

    with col1:
        first_term = st.number_input(
            "First Term",
            value=1.0,
            step=1.0,
            help="The first term of the geometric sequence")

    with col2:
        common_ratio = st.number_input(
            "Common Ratio",
            value=2.0,
            step=0.1,
            help="The constant ratio between consecutive terms")

    with col3:
        num_terms = st.number_input(
            "Number of Terms",
            value=10,
            min_value=1,
            max_value=1000,
            step=1,
            help="The number of terms to generate (must be positive)")

    # Input validation
    if num_terms <= 0:
        st.error("Number of terms must be a positive integer.")
        return

    if num_terms > 1000:
        st.warning(
            "For performance reasons, the number of terms is limited to 1000.")
        return

    # Generate sequence button
    if st.button("Generate Sequence", type="primary"):
        try:
            # Generate the geometric sequence
            sequence = generate_geometric_sequence(first_term, common_ratio,
                                                   int(num_terms))

            # Display sequence information
            st.success(
                f"Generated geometric sequence with {len(sequence)} terms:")

            # Display sequence formula
            st.markdown(
                f"**Formula:** a_n = {first_term} × {common_ratio}^(n-1)")

            # Display the sequence as a numbered list
            st.subheader("Geometric Sequence:")

            # Create two columns for better display of longer sequences
            if len(sequence) > 20:
                col1, col2 = st.columns(2)
                mid_point = len(sequence) // 2

                with col1:
                    for i, term in enumerate(sequence[:mid_point], 1):
                        if isinstance(term, float) and term.is_integer():
                            st.write(f"{i}. {int(term)}")
                        else:
                            st.write(f"{i}. {term}")

                with col2:
                    for i, term in enumerate(sequence[mid_point:],
                                             mid_point + 1):
                        if isinstance(term, float) and term.is_integer():
                            st.write(f"{i}. {int(term)}")
                        else:
                            st.write(f"{i}. {term}")
            else:
                # Display in single column for shorter sequences
                for i, term in enumerate(sequence, 1):
                    if isinstance(term, float) and term.is_integer():
                        st.write(f"{i}. {int(term)}")
                    else:
                        st.write(f"{i}. {term}")

            # Display sequence summary
            st.markdown("---")
            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("First Term", sequence[0] if sequence else "N/A")

            with col2:
                st.metric("Last Term", sequence[-1] if sequence else "N/A")

            with col3:
                sequence_sum = sum(sequence)
                st.metric("Sum of Terms", sequence_sum)

            # Option to display sequence as comma-separated values
            with st.expander("View as comma-separated values"):
                formatted_sequence = [
                    int(term)
                    if isinstance(term, float) and term.is_integer() else term
                    for term in sequence
                ]
                st.code(", ".join(map(str, formatted_sequence)))

        except Exception as e:
            st.error(
                f"An error occurred while generating the sequence: {str(e)}")

    # Information section
    with st.expander("About Geometric Sequences"):
        st.markdown("""
        **What is a Geometric Sequence?**
        
        A geometric sequence is a sequence of numbers where each term after the first is obtained by multiplying the previous term by a constant value (called the common ratio).
        
        **Formula:**
        - General term: a_n = a_1 × r^(n-1)
        - Where:
          - a_n = nth term
          - a_1 = first term
          - r = common ratio
          - n = term position
        
        **Examples:**
        - Sequence: 2, 6, 18, 54, 162...
        - First term (a_1) = 2
        - Common ratio (r) = 3
        - Formula: a_n = 2 × 3^(n-1)
        """)


if __name__ == "__main__":
    main()
