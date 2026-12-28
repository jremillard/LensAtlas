# Miniature camera lens, 6 elements, 3.59 mm, f/2.25

- lens: US9557530B2/embodiment-1
- source: US9557530B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.59
- f_number: 2.25
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.59 mm at f/2.25, with a half field of 38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.185 | air | stop |
| 2 | 1.701 | 0.353 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.747 | 0.104 | air | asphere |
| 4 | 1.194 | 0.258 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.745 | 0.082 | air | asphere |
| 6 | 2.218 | 0.2 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.175 | 0.254 | air | asphere |
| 8 | -11.788 | 0.595 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.555 | 0.05 | air | asphere |
| 10 | -2.161 | 0.539 | 1.639 / 23.5 | element 5, asphere |
| 11 | 23.51 | 0.281 | air | asphere |
| 12 | 1.236 | 0.753 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.247 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.685 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.044694 | -3.6406E-02 | 8.5007E-02 | -2.1816E-01 | 3.3758E-01 | -2.5767E-01 | 2.5058E-02 | 0 |
| 3 | -9.343 | -9.6291E-02 | -3.4372E-02 | -6.8727E-02 | 2.176E-01 | -2.2263E-01 | -4.8586E-02 | 0 |
| 4 | -3.6943 | -3.1499E-03 | -1.083E-01 | -4.3632E-01 | 2.2024E-01 | 3.8293E-01 | -5.7653E-01 | 0 |
| 5 | 1.27 | -1.5183E-01 | 5.059E-02 | -8.7959E-01 | 3.7932E-01 | 9.4894E-01 | -6.9469E-01 | 0 |
| 6 | 3.0407 | -4.4656E-01 | 3.3078E-01 | -9.4841E-01 | 1.6792E+00 | -1.0598E+00 | 1.8243E-01 | 0 |
| 7 | -11.685 | -1.3346E-01 | 3.6992E-02 | -3.3161E-01 | 1.4653E+00 | -1.6747E+00 | 5.8059E-01 | 0 |
| 8 | -30.045 | -1.8204E-02 | -1.5403E-01 | 4.5618E-01 | -1.1852E+00 | 1.82E+00 | -1.1296E+00 | 1.923E-01 |
| 9 | -5.8603 | -1.9287E-01 | -6.9609E-02 | 1.2324E-01 | 2.0168E-02 | -2.943E-02 | 3.5687E-03 | 0 |
| 10 | -18.166 | -3.4202E-01 | 5.3098E-01 | -1.2469E+00 | 2.0099E+00 | -1.6838E+00 | 7.0849E-01 | -1.3871E-01 |
| 11 | -49.998 | -4.6654E-01 | 8.1453E-01 | -1.0546E+00 | 8.9036E-01 | -4.2588E-01 | 1.0476E-01 | -1.0354E-02 |
| 12 | -0.70654 | -6.0137E-01 | 5.1602E-01 | -4.6121E-01 | 2.8307E-01 | -9.9408E-02 | 1.8265E-02 | -1.3804E-03 |
| 13 | -1.2811 | -2.6076E-01 | 1.419E-01 | -6.4212E-02 | 2.0179E-02 | -4.0448E-03 | 4.6146E-04 | -2.2601E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.59 | mm | 0.0144 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 32.17 | mm | 0.257 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.96 | mm | 0.0477 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 321.19 | mm | 2.57 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.23 | mm | 0.0258 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.07 | mm | 0.0246 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.51 | mm | 0.0841 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
