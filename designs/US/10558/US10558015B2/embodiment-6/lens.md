# Wide-angle lens, 6 elements, 2.855 mm, f/1.6

- lens: US10558015B2/embodiment-6
- source: US10558015B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.855
- f_number: 1.6
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 2 aspheric surfaces. The focal length is 2.855 mm at f/1.6,
with a half field of 100 degrees.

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
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.23844631 | 6.273 | 1.639 / 44.87 | element 1 |
| 2 | 8.221048079 | 5.354 | air |  |
| 3 | -46.51362775 | 1.739 | 1.497 / 81.61 | element 2 |
| 4 | 5.322993263 | 9.457 | air |  |
| 5 | 57.21627912 | 8.777 | 1.639 / 44.87 | element 3 |
| 6 | -11.28176743 | -0.626 | air |  |
| 7 | infinity | 0.676 | air | stop |
| 8 | 6.882336686 | 7.43 | 1.497 / 81.61 | element 4 |
| 9 | -8.474933928 | 0.064 | air |  |
| 10 | -8.331350283 | 0.551 | 2.003 / 19.32 | element 5 |
| 11 | 24.72557979 | 1.212 | air |  |
| 12 | 6.443730017 | 7.3 | 1.565 / 58 | element 6, asphere |
| 13 | -13.51157637 | 0.8 | air | asphere |
| 14 | infinity | 0.5 | 1.517 / 64.13 |  |
| 15 | infinity | 0.495 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -4.575855 | 1.264085E-03 | -6.536424E-05 | 2.537458E-06 | -7.782257E-08 |
| 13 | -34.96281 | 1.432606E-03 | 8.152553E-06 | -2.088992E-06 | -2.009944E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.855 | mm | 0.0114 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.808 | mm | 0.126 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.483 | mm | 0.0759 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.455 | mm | 0.124 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.086 | mm | 0.0727 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.107 | mm | 0.0489 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.872 | mm | 0.071 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -6.16153): printed element focal length differs about
  1% from the listed index (high-dispersion material), apparently another wavelength.
