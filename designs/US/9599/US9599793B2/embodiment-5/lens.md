# Wide-angle lens, 6 elements, 3.829 mm, f/2

- lens: US9599793B2/embodiment-5
- source: US9599793B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.829
- f_number: 2
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.829 mm at f/2,
with a half field of 45 degrees.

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
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.19934 | air | stop |
| 2 | 2.48458 | 0.347651 | 1.565 / 58 | element 1, asphere |
| 3 | 8.36077 | 0.293601 | air | asphere |
| 4 | -4.94937 | 0.23 | 1.583 / 30.2 | element 2, asphere |
| 5 | -5.79969 | 0.211262 | air | asphere |
| 6 | 10.20297 | 0.23 | 1.65 / 21.4 | element 3, asphere |
| 7 | 3.5127 | 0.0725 | air | asphere |
| 8 | 4.0967 | 0.458574 | 1.565 / 58 | element 4, asphere |
| 9 | -18.0776 | 0.498936 | air | asphere |
| 10 | -2.4555 | 1.189357 | 1.565 / 58 | element 5, asphere |
| 11 | -1.16557 | 0.130122 | air | asphere |
| 12 | 2.80371 | 0.76562 | 1.583 / 30.2 | element 6, asphere |
| 13 | 1.03137 | 1 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.36424 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.298197 | 7.39343E-03 | 5.06119E-03 | 1.71347E-04 | -2.25134E-04 | 0 | 0 |
| 3 | 50 | -1.76294E-02 | -4.44747E-03 | 1.54839E-03 | -6.26205E-03 | 0 | 0 |
| 4 | 12.871806 | -4.48912E-02 | -4.348E-04 | 7.37143E-03 | -1.74412E-02 | 0 | 0 |
| 5 | 20.979634 | -8.00832E-02 | 8.65855E-03 | -1.7039E-03 | -7.7247E-03 | 0 | 0 |
| 6 | -31.77981 | -1.05376E-01 | 6.03692E-03 | -1.18431E-02 | -5.80567E-03 | 0 | 0 |
| 7 | -34.010909 | -3.56502E-02 | 9.64506E-03 | -4.24801E-03 | 1.64787E-04 | 0 | 0 |
| 8 | -50 | -2.73951E-02 | 7.53633E-04 | 1.12112E-03 | -8.61837E-04 | 0 | 0 |
| 9 | 3.519367 | -2.27306E-02 | -1.401E-03 | -2.25616E-03 | 7.18839E-04 | 0 | 0 |
| 10 | -4.814215 | -2.47543E-02 | 2.86671E-03 | 1.41872E-04 | 2.74726E-04 | 1.08529E-04 | -3.58395E-05 |
| 11 | -2.187072 | -3.01374E-02 | 3.69068E-04 | -3.05762E-04 | -4.5142E-05 | 2.49954E-05 | 1.51466E-05 |
| 12 | -22.179587 | -2.02526E-02 | -1.18643E-03 | -1.98851E-04 | 4.69571E-05 | 9.61642E-06 | -2.53001E-06 |
| 13 | -4.527632 | -2.05844E-02 | 2.44948E-03 | -2.49597E-04 | 4.82476E-06 | 7.54817E-07 | -4.81098E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8293 | mm | 0.0153 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.126 | mm | 0.049 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -64.3092 | mm | 0.514 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.3547 | mm | 0.0668 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.9557 | mm | 0.0476 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.9463 | mm | 0.0236 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.328 | mm | 0.0266 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 8, 10, 11
  are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
