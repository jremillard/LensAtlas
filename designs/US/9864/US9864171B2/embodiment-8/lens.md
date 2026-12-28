# Miniature camera lens, 5 elements, 5.04 mm, f/2.85

- lens: US9864171B2/embodiment-8
- source: US9864171B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.04
- f_number: 2.85
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.04 mm at f/2.85, with a half field of 24 degrees.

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
- Half field: 24.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.377 | air | stop |
| 2 | 1.229 | 0.574 | 1.544 / 55.9 | element 1, asphere |
| 3 | 33.442 | 0.098 | air | asphere |
| 4 | 4.061 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.356 | 0.319 | air | asphere |
| 6 | 4.347 | 0.25 | 1.639 / 23.5 | element 3, asphere |
| 7 | 4.763 | 1.21 | air | asphere |
| 8 | -8.648 | 0.3 | 1.544 / 55.9 | element 4, asphere |
| 9 | 4.435 | 0.123 | air | asphere |
| 10 | 11.338 | 0.575 | 1.639 / 23.5 | element 5, asphere |
| 11 | -54.039 | 0.244 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.489 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.043351 | 9.3752E-03 | -1.111E-02 | 1.2668E-02 | -4.8302E-03 | 0 | 0 | 0 |
| 3 | -1 | 2.8757E-02 | -1.284E-02 | 8.4014E-02 | -7.1525E-02 | 0 | 0 | 0 |
| 4 | -1 | -1.9691E-01 | 3.4551E-01 | -8.1231E-02 | -1.0206E-01 | 0 | 0 | 0 |
| 5 | 1.1847 | -3.4324E-01 | 5.8295E-01 | -3.2692E-01 | 3.8781E-01 | 0 | 0 | 0 |
| 6 | 9.0055 | -5.8596E-02 | 1.4156E-01 | 2.2314E-01 | -2.1913E-01 | 0 | 0 | 0 |
| 7 | -1 | 9.0187E-02 | 2.5772E-02 | 4.5101E-01 | -5.2796E-01 | 1.3228E-01 | 0 | 0 |
| 8 | -1 | -5.3935E-02 | -1.3216E-01 | 1.9727E-01 | -1.3633E-01 | 5.7659E-02 | -1.3499E-02 | 1.3083E-03 |
| 9 | -1 | 8.2366E-03 | -9.9224E-02 | 5.2752E-02 | -1.8475E-02 | 8.215E-03 | -2.8456E-03 | 3.7615E-04 |
| 10 | -26.605 | -3.2572E-02 | 1.0214E-01 | -1.9597E-01 | 1.4279E-01 | -5.1307E-02 | 9.1047E-03 | -6.3354E-04 |
| 11 | -72.579 | -9.3396E-02 | 9.1349E-02 | -9.5207E-02 | 5.3534E-02 | -1.6498E-02 | 2.6502E-03 | -1.7113E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.04 | mm | 0.0202 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.31 | mm | 0.0265 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 63.02 | mm | 0.504 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.34 | mm | 0.0427 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.72 | mm | 0.118 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
