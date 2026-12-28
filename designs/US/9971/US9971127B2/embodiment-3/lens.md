# Wide-angle lens, 7 elements, 4.487 mm, f/1.2

- lens: US9971127B2/embodiment-3
- source: US9971127B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.487
- f_number: 1.2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 4 aspheric surfaces. The focal length is 4.487 mm at f/1.2,
with a half field of 70 degrees.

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
- Half field: 70.0012 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.04397949 | 1.749 | 1.618 / 49.82 | element 1 |
| 2 | 9.12476488 | 6.648 | air |  |
| 3 | -24.36336093 | 1.974 | 1.517 / 64.2 | element 2 |
| 4 | 8.886733083 | 3.474 | air |  |
| 5 | 53.4804248 | 15.99 | 2.001 / 29.13 | element 3 |
| 6 | -15.92176181 | -0.906 | air |  |
| 7 | infinity | 2.186 | air | stop |
| 8 | 42.93756248 | 6.318 | 1.565 / 58 | element 4, asphere |
| 9 | -10.55595881 | 0.05 | air | asphere |
| 10 | -15.84988616 | 1.082 | 2.003 / 19.32 | element 5 |
| 11 | 33.14881544 | 2.052 | air |  |
| 12 | 35.16946959 | 7.296 | 1.497 / 81.61 | element 6 |
| 13 | -12.67666575 | 0.05 | air |  |
| 14 | 9.087321757 | 9.435 | 1.565 / 58 | element 7, asphere |
| 15 | 14.60745978 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 1.309 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -48.10363 | -1.541186E-04 | -5.488822E-06 | 1.022833E-07 | -3.988831E-09 |
| 9 | 0.3474113 | -1.529356E-04 | 3.184182E-06 | -4.357874E-08 | -1.020702E-10 |
| 14 | -2.246088 | 2.592427E-04 | -5.186554E-07 | 7.376083E-09 | 3.518355E-11 |
| 15 | -16.15053 | 7.490079E-04 | -2.241914E-05 | 8.604405E-07 | -8.058894E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4869 | mm | 0.0179 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -23.588 | mm | 0.189 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.314429 | mm | 0.0985 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.774 | mm | 0.11 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.616502 | mm | 0.125 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.479 | mm | 0.0838 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 19.705845 | mm | 0.158 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 26.217666 | mm | 0.21 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -10.5738): element focal lengths are computed at the
  555 nm reference wavelength, the printed indices are d-line values (about 0.9% difference for
  high-dispersion glass).
