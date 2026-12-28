# Wide-angle lens, 7 elements, 3.467 mm, f/1.6

- lens: US9857565B2/embodiment-5
- source: US9857565B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.467
- f_number: 1.6
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 2 aspheric surfaces. The focal length is 3.467 mm at f/1.6,
with a half field of 90 degrees.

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
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.48679141 | 1.489 | 1.702 / 41.15 | element 1 |
| 2 | 6.419332865 | 4.573 | air |  |
| 3 | -19.16655049 | 1.301 | 1.569 / 56.04 | element 2 |
| 4 | 6.394822017 | 2.872 | air |  |
| 5 | 27.14850752 | 10.621 | 2.001 / 29.13 | element 3 |
| 6 | -12.16563316 | -0.479 | air |  |
| 7 | infinity | 0.557 | air | stop |
| 8 | 8.041061479 | 5.802 | 1.497 / 81.61 | element 4 |
| 9 | -7.174159407 | 0.05 | air |  |
| 10 | -7.229347326 | 0.899 | 2.003 / 19.32 | element 5 |
| 11 | 11.87364179 | 0.628 | air |  |
| 12 | 16.25714361 | 4.191 | 1.673 / 38.15 | element 6 |
| 13 | -8.157180507 | 0.243 | air |  |
| 14 | 10.76452497 | 3.08 | 1.565 / 58 | element 7, asphere |
| 15 | 121.9808181 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 2.878 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -2.231224 | -6.00086E-04 | -2.875629E-05 | 9.824847E-08 | -2.749986E-08 |
| 15 | 37.72126 | -8.405217E-04 | -3.341627E-05 | 6.200547E-07 | -7.750928E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4675 | mm | 0.0139 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.405 | mm | 0.0992 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.25 | mm | 0.066 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.648989 | mm | 0.0772 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.717 | mm | 0.0697 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.338 | mm | 0.0347 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.63 | mm | 0.069 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 20.624057 | mm | 0.165 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -4.37688): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
