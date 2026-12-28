# Wide-angle lens, 5 elements, 2.992 mm, f/1.8

- lens: US10215967B2/embodiment-2
- source: US10215967B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.992
- f_number: 1.8
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 8 aspheric surfaces. The focal length is 2.992 mm at f/1.8,
with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.28355142 | 7.626 | 2.001 / 29.13 | element 1, conic |
| 2 | 6.432837885 | 6.878 | air | conic |
| 3 | -22.13007388 | 14.559 | 2.002 / 19.32 | element 2, asphere |
| 4 | -21.40167373 | 5.335 | air | asphere |
| 5 | infinity | 2.398 | air | stop |
| 6 | 8.216475952 | 3.448 | 1.497 / 81.56 | element 3, asphere |
| 7 | -17.28460176 | 0.2 | air | asphere |
| 8 | 5.643232228 | 3.32 | 1.497 / 81.56 | element 4, asphere |
| 9 | -7.804216348 | 0.2 | air | asphere |
| 10 | -8.698915212 | 1.39 | 2.002 / 19.32 | element 5, asphere |
| 11 | 15.15272318 | 2.646 | air | asphere |
| 12 | infinity | 1 | 1.517 / 64.135 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.0001 | 0 | 0 |
| 2 | -0.0001 | 0 | 0 |
| 3 | 0 | 7.051013E-05 | 0 |
| 4 | 0 | 2.111711E-04 | 0 |
| 6 | 0 | 3.167979E-04 | 0 |
| 7 | 0 | 1.692276E-04 | 0 |
| 8 | 0 | -1.968708E-04 | 0 |
| 9 | 0 | 1.601234E-03 | 0 |
| 10 | 0 | 3.571781E-04 | 9.208944E-07 |
| 11 | 0 | 8.994073E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9922 | mm | 0.012 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.92369 | mm | 0.0714 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 59.9451 | mm | 0.48 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.7622 | mm | 0.0941 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.19594 | mm | 0.0576 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.42046 | mm | 0.0434 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants, distance to the image, aspheric terms.
- Surface 3 A4 is printed 7.051013E-03; read as 7.051013E-05, which agrees with the printed profile
  arc length and gives a sharp image at F/1.8.
- **Doubtful value** `f_element2` (calculated 58.9726): printed 59.9451, the table radii, thickness
  and index give 58.97.
- **Doubtful value** `f_element5` (calculated -5.359): printed -5.42046, the table gives -5.359.
