# Miniature camera lens, 5 elements, 5.69 mm, f/3

- lens: USRE47014E/example-1
- source: USRE47014E
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.69
- f_number: 3
- half_field_deg: 34.18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic INC from the patent "Imaging lens". It has 5 elements and 9
aspheric surfaces. The focal length is 5.69 mm at f/3, with a half field of 34.18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.18 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.7839 | 0.53697 | 1.5346 / 56.3 | element 1, asphere |
| 3 | -36.8497 | 0.08287 | air | asphere |
| 4 | 8.1562 | 0.3 | 1.6142 / 26 | element 2, asphere |
| 5 | 2.024 | 0.49004 | air |  |
| 6 | 4.7722 | 0.5446 | 1.5346 / 56.3 | element 3, asphere |
| 7 | 6.5369 | 0.48711 | air | asphere |
| 8 | -1.6692 | 0.44978 | 1.5346 / 56.3 | element 4, asphere |
| 9 | -1.7486 | 0.2743 | air | asphere |
| 10 | 3.1053 | 0.99632 | 1.5346 / 56.3 | element 5, asphere |
| 11 | 2.6949 | 0.9 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.12 |  |
| 13 | infinity | 1.09751 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.6414807E-03 | 3.4244562E-02 | -3.5162391E-02 | 7.2884223E-03 | 1.6282392E-02 | -1.328657E-02 | 0 |
| 3 | 0 | 7.921178E-02 | -4.3839669E-02 | -7.6746172E-03 | -1.1892911E-02 | -1.0264347E-02 | 1.3571981E-02 | 0 |
| 4 | 0 | 6.8255774E-02 | -5.5078565E-02 | -8.4020557E-03 | -1.3405905E-02 | -3.3193102E-03 | 1.402615E-02 | 0 |
| 6 | 0 | -6.8806298E-02 | 5.5162308E-03 | 9.5610071E-03 | -7.702623E-03 | -1.1260551E-02 | 5.1394464E-03 | 0 |
| 7 | 0 | -8.3816907E-02 | 6.4066471E-03 | -7.849937E-03 | -1.9790795E-02 | 4.0753526E-03 | 1.8631791E-04 | 0 |
| 8 | 0 | 1.1254679E-01 | -1.3203205E-01 | 1.4635128E-01 | -9.0218095E-02 | 2.7510752E-03 | 6.2647402E-03 | 0 |
| 9 | -0.9158986 | 3.5033555E-02 | 4.7692822E-03 | 1.0837748E-02 | -5.3011858E-03 | 3.5563263E-04 | 7.083729E-05 | 0 |
| 10 | 0 | -9.1591404E-02 | 3.1997817E-02 | -8.0405225E-03 | 8.1598968E-04 | 1.291347E-04 | -4.2574901E-05 | 3.0352929E-06 |
| 11 | -7.263842 | -4.6752322E-02 | 1.3616036E-02 | -3.4575303E-03 | 5.7070286E-04 | -6.0882678E-05 | 4.2759142E-06 | -1.7802666E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.69 | mm | 0.0228 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
