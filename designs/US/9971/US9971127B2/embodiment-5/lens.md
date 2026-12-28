# Wide-angle lens, 7 elements, 3.208 mm, f/1.4

- lens: US9971127B2/embodiment-5
- source: US9971127B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.208
- f_number: 1.4
- half_field_deg: 89.95
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 4 aspheric surfaces. The focal length is 3.208 mm at f/1.4,
with a half field of 89.95 degrees.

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
- Half field: 89.9474 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.96518516 | 7.241 | 1.618 / 49.82 | element 1 |
| 2 | 9.326358432 | 3.534 | air |  |
| 3 | 11.02214211 | 1.521 | 1.565 / 58 | element 2, asphere |
| 4 | 4.170734261 | 5.091 | air | asphere |
| 5 | -150.4983169 | 15.587 | 1.904 / 31.32 | element 3 |
| 6 | -16.45491092 | 3.848 | air |  |
| 7 | infinity | -0.931 | air | stop |
| 8 | 8.004786547 | 1.96 | 1.497 / 81.61 | element 4 |
| 9 | -24.10487564 | 1.315 | air |  |
| 10 | -16.57233815 | 0.302 | 2.003 / 19.32 | element 5 |
| 11 | 53.33317594 | 0.05 | air |  |
| 12 | 8.047429469 | 2.213 | 1.497 / 81.61 | element 6 |
| 13 | -41.49798653 | 2.951 | air |  |
| 14 | 7.762139792 | 1.894 | 1.565 / 58 | element 7, asphere |
| 15 | 10.40443208 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 2.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -4.06085 | 4.751371E-04 | -2.025884E-05 | 2.307831E-07 | -8.732409E-10 |
| 4 | -0.7471441 | 8.049739E-04 | -9.449005E-06 | -8.340413E-07 | 1.642162E-08 |
| 14 | -5.586348 | -3.840736E-04 | -5.22858E-05 | -9.780278E-06 | 3.755641E-07 |
| 15 | 0.8151493 | -6.745706E-05 | -6.182507E-05 | -5.640611E-06 | 3.911371E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2083 | mm | 0.0128 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -17.575 | mm | 0.141 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.872126 | mm | 0.103 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.261 | mm | 0.154 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.313954 | mm | 0.0985 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.467 | mm | 0.0997 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.735755 | mm | 0.11 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 42.820864 | mm | 0.343 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
- **Doubtful value** `f_element5` (calculated -12.5785): element focal lengths are computed at the
  555 nm reference wavelength, the printed indices are d-line values (about 0.9% difference for
  high-dispersion glass).
