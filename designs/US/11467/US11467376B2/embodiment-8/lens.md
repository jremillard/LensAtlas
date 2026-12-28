# Telephoto lens, 3 elements, 30.12 mm, f/3.76

- lens: US11467376B2/embodiment-8
- source: US11467376B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: telephoto lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.12
- f_number: 3.76
- half_field_deg: 4.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, imaging apparatus and electronic device". It has 3 elements and 2 aspheric surfaces. The
focal length is 30.12 mm at f/3.76, with a half field of 4.7 degrees.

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
- Half field: 4.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.171 | air | stop |
| 2 | 7.163 | 1.683 | 1.804 / 46.6 | element 1 |
| 3 | 23.358 | 0.021 | air |  |
| 4 | 12.137 | 1.371 | 1.847 / 23.8 | element 2 |
| 5 | 6.152 | 1.33 | air |  |
| 6 | -11.455 | 0.844 | 1.566 / 37.4 | element 3, asphere |
| 7 | -12.227 | -0.127 | air | asphere |
| 8 | infinity | 5.127 | air |  |
| 9 | infinity | 13.007 | 1.772 / 49.6 |  |
| 10 | infinity | 1 | air |  |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 8.815 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -2.7083E-04 | 4.0677E-05 | 1.9472E-05 | -4.5093E-06 | 5.9027E-07 | -4.1159E-08 | 1.166E-09 |
| 7 | 0 | 2.3203E-04 | 2.0983E-05 | 2.8254E-05 | -6.4932E-06 | 8.5366E-07 | -5.9049E-08 | 1.6634E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.12 | mm | 0.12 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.28 | mm | 0.0982 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.47 | mm | 0.132 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -529.69 | mm | 4.24 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
