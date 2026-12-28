# Wide-angle lens, 7 elements, 1.06 mm, f/2

- lens: US9823445B2/embodiment-2
- source: US9823445B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.06
- f_number: 2
- half_field_deg: 96.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
image capturing unit and electronic device". It has 7 elements and 10 aspheric surfaces. The focal
length is 1.06 mm at f/2, with a half field of 96.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 96.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.03 | 1.05 | 1.589 / 61.3 | element 1 |
| 2 | 2.945 | 1.785 | air |  |
| 3 | 38.615 | 0.7 | 1.535 / 55.8 | element 2, asphere |
| 4 | 1.371 | 1.188 | air | asphere |
| 5 | -2.305 | 0.65 | 1.535 / 55.8 | element 3, asphere |
| 6 | 20 | 0.096 | air | asphere |
| 7 | 2.243 | 1.038 | 1.583 / 30.2 | element 4, asphere |
| 8 | -2.288 | 0.07 | air | asphere |
| 9 | infinity | 0.215 | air | stop |
| 10 | 2.777 | 0.699 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.578 | 0.01 | 1.514 / 38.8 | element 6, asphere |
| 12 | 0.542 | 2.12 | 1.535 / 55.8 | element 7, asphere |
| 13 | -2.12 | 0.8 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.481 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 51.973 | 7.7033E-04 | 6.9409E-04 | 0 | 0 | 0 |
| 4 | -0.010911 | -3.9849E-02 | -1.3512E-02 | 0 | 0 | 0 |
| 5 | -6.6135 | -1.8397E-01 | 4.8583E-02 | 0 | 0 | 0 |
| 6 | 80.019 | -1.3373E-01 | 4.0194E-02 | 0 | 0 | 0 |
| 7 | -1.0174 | -3.4727E-02 | 7.2045E-03 | 0 | 0 | 0 |
| 8 | -7.3486 | 5.1051E-03 | -7.9234E-03 | 0 | 0 | 0 |
| 10 | 0.0067376 | -2.2498E-02 | -3.9454E-03 | 0 | 0 | 0 |
| 11 | -0.85285 | -5.0621E-01 | 6.5673E-01 | -7.2263E-01 | 4.1633E-01 | -1.0131E-01 |
| 12 | -1.0846 | -9.4166E-01 | 2.5888E+00 | -3.3215E+00 | 2.0647E+00 | -5.0687E-01 |
| 13 | -11.732 | -1.0554E-01 | 1.1353E-01 | -7.5761E-02 | 2.8205E-02 | -4.671E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.06 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.72 | mm | 0.0538 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.68 | mm | 0.0214 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.83 | mm | 0.0306 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.12 | mm | 0.017 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1.12 | mm | 0.00896 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
