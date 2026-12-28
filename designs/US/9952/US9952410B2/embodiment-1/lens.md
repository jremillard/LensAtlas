# Wide-angle lens, 6 elements, 1.3 mm, f/2.2

- lens: US9952410B2/embodiment-1
- source: US9952410B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.3
- f_number: 2.2
- half_field_deg: 98
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.3 mm at f/2.2, with a half field of 98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.372 | 0.771 | 1.535 / 55.8 | element 1, asphere |
| 2 | 2.532 | 2.006 | air | asphere |
| 3 | -1.599 | 1.048 | 1.544 / 56 | element 2, asphere |
| 4 | -2.178 | 0.665 | air | asphere |
| 5 | infinity | 0.057 | air | stop |
| 6 | 2.346 | 0.633 | 1.535 / 55.8 | element 3, asphere |
| 7 | -1.438 | 0.219 | air | asphere |
| 8 | -1.978 | 0.942 | 1.535 / 55.8 | element 4, asphere |
| 9 | -0.672 | 0.165 | air | asphere |
| 10 | -0.52 | 0.3 | 1.639 / 23.5 | element 5, asphere |
| 11 | -4.119 | 0.05 | air | asphere |
| 12 | -5.692 | 1.139 | 1.544 / 56 | element 6, asphere |
| 13 | -0.791 | 0.05 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.1333 | 1.0707E-03 | -6.3694E-05 | 0 | 0 | 0 | 0 |
| 2 | 0.45695 | -5.3021E-03 | 2.6378E-03 | 0 | 0 | 0 | 0 |
| 3 | -0.89258 | 4.602E-02 | 3.8413E-03 | -2.774E-03 | 1.2395E-04 | 0 | 0 |
| 4 | -1.6234 | 8.6146E-02 | -2.9275E-02 | 4.2555E-02 | -1.9429E-02 | 0 | 0 |
| 6 | -19.949 | 2.5133E-01 | -5.6453E-01 | 1.7357E+00 | -4.897E+00 | 4.2472E+00 | 0 |
| 7 | -4.4921 | 6.242E-02 | -6.7775E-01 | 1.6569E+00 | -3.5854E+00 | 2.3244E+00 | 0 |
| 8 | -5.7012 | 1.6563E-01 | -5.7413E-01 | -4.2888E-02 | -2.6358E-02 | 0 | 0 |
| 9 | -1.6815 | 4.1948E-01 | -4.6713E-01 | -5.6339E-01 | 1.2353E+00 | -6.0106E-01 | 0 |
| 10 | -1.1763 | 4.8429E-01 | -4.2238E-01 | 2.8142E-01 | -1.1807E-01 | 0 | 0 |
| 11 | 3.4876 | -2.1619E-01 | 6.4159E-01 | -4.8961E-01 | 1.4476E-01 | -1.145E-02 | 0 |
| 12 | 4.1727 | 1.5376E-01 | 2.6768E-02 | -4.7176E-02 | 1.3688E-02 | 1.3112E-03 | -8.2218E-04 |
| 13 | -1.8571 | 1.4973E-01 | 9.732E-02 | -2.396E-01 | 1.8413E-01 | -5.6926E-02 | 5.9674E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.75 | mm | 0.054 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -30.4 | mm | 0.243 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.77 | mm | 0.0142 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.96 | mm | 0.00768 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.56 | mm | 0.0125 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
