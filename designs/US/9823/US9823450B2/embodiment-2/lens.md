# Wide-angle lens, 5 elements, 3.081 mm, f/2

- lens: US9823450B2/embodiment-2
- source: US9823450B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.081
- f_number: 2
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 8 aspheric surfaces. The focal length is 3.081 mm at f/2,
with a half field of 60 degrees.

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
- Half field: 59.9987 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.37605 | 1.004 | 1.716 / 51.24 | element 1 |
| 2 | 4.43983 | 12.141 | air |  |
| 3 | 6.20939 | 1.509 | 1.565 / 58 | element 2, asphere |
| 4 | -7.46235 | 0 | air | asphere |
| 5 | infinity | 3.32 | air | stop |
| 6 | -6.13192 | 0.752 | 1.645 / 21.64 | element 3, asphere |
| 7 | 4.52551 | 0.053 | air | asphere |
| 8 | 5.23462 | 3.609 | 1.565 / 58 | element 4, asphere |
| 9 | -3.63238 | 0.348 | air | asphere |
| 10 | 10.40814 | 3.034 | 1.565 / 58 | element 5, asphere |
| 11 | 9.28675 | 0.5 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.135 |  |
| 13 | infinity | 0.737 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.498659 | -3.21413E-04 | -1.57743E-05 | 1.6964E-06 | -1.06465E-06 |
| 4 | -1.034971 | 1.07302E-03 | 3.25588E-05 | -1.82132E-05 | 8.87284E-07 |
| 6 | 0 | -6.80952E-03 | -1.24342E-04 | 1.89297E-05 | -1.67146E-06 |
| 7 | 0 | -7.96667E-03 | 1.3676E-04 | -5.83443E-06 | 2.52258E-07 |
| 8 | -0.097327 | -3.57417E-03 | -1.21502E-04 | 2.06714E-05 | -4.81015E-07 |
| 9 | -0.461395 | -1.58346E-03 | 5.01617E-04 | -3.01339E-05 | 1.28435E-06 |
| 10 | -5.337896 | -3.37376E-03 | 4.86363E-04 | -1.84712E-05 | 6.29051E-08 |
| 11 | 1.874786 | -1.96202E-03 | -3.19655E-04 | 7.01115E-05 | -1.91E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.081 | mm | 0.0123 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.127 | mm | 0.057 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.229 | mm | 0.0498 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.898 | mm | 0.0312 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.437 | mm | 0.0355 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7146.16 | mm | 57.2 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is blurred away from the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed. A8 =
  -2.82132E-05 on surface 4 would make it sharper.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -6567.67): nearly powerless lens (f = -7146), its
  focal length is extremely sensitive to the index; consistent with the 555 nm reference wavelength
  against d-line indices.
