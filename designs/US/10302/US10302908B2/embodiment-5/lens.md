# Wide-angle lens, 6 elements, 2.555 mm, f/2

- lens: US10302908B2/embodiment-5
- source: US10302908B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.555
- f_number: 2
- half_field_deg: 89.94
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical image
capturing system". It has 6 elements and 10 aspheric surfaces. The focal length is 2.555 mm at f/2,
with a half field of 89.94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.943 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.08445 | 0.878363 | 1.59349 / 67 | element 1 |
| 2 | 5.38456 | 1.762624 | air |  |
| 3 | 14.13393 | 0.735907 | 1.565 / 58 | element 2, asphere |
| 4 | 2.3699 | 1.50861 | air | asphere |
| 5 | 5.18797 | 4.008553 | 1.65 / 21.4 | element 3, asphere |
| 6 | 9.66187 | 0.430316 | air | asphere |
| 7 | infinity | 0.578034 | air | stop |
| 8 | -18.8149 | 1.319616 | 1.565 / 58 | element 4, asphere |
| 9 | -3.38679 | 0.094508 | air | asphere |
| 10 | 5.95244 | 3.353675 | 1.565 / 58 | element 5, asphere |
| 11 | -3.57578 | 0.081438 | air | asphere |
| 12 | -3.29245 | 1.183025 | 1.65 / 21.4 | element 6, asphere |
| 13 | -7.86314 | 0.5 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 2.715328 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 3.664034 | 7.15778E-04 | -2.89941E-06 | -1.43016E-07 | -3.19507E-08 |
| 4 | -0.592161 | -3.36189E-03 | 7.55903E-05 | 2.90932E-05 | -1.21715E-06 |
| 5 | -3.616903 | 1.31594E-04 | 3.55809E-05 | 1.51621E-06 | 9.25671E-09 |
| 6 | 19.93441 | 5.413E-03 | 3.46193E-04 | 3.778E-04 | 1.55075E-05 |
| 8 | 39.762995 | 2.47499E-03 | -1.67374E-04 | -1.34995E-04 | 2.35573E-05 |
| 9 | 0.625535 | -8.178E-04 | -2.83858E-04 | -1.63484E-05 | -9.95587E-06 |
| 10 | -1.320795 | -9.75766E-04 | -5.24725E-05 | 1.04915E-06 | -2.40475E-06 |
| 11 | -0.018458 | -1.27375E-03 | 1.73659E-04 | 7.04051E-06 | 1.15367E-06 |
| 12 | -0.137758 | 3.64019E-04 | -9.76519E-06 | 2.23648E-05 | 2.32023E-06 |
| 13 | -13.760266 | 1.67432E-03 | 8.41341E-07 | -9.75738E-06 | 2.30307E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.555 | mm | 0.0102 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.2593 | mm | 0.0901 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.14001 | mm | 0.0411 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.6176 | mm | 0.101 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.06853 | mm | 0.0565 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.51634 | mm | 0.0361 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.62837 | mm | 0.077 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 12.7401): patent computes focal lengths at its 555 nm
  reference wavelength; the table's indices are d-line (about 1% for high-dispersion elements).
