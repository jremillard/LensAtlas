# Wide-angle lens, 6 elements, 2.385 mm, f/2

- lens: US9880396B2/embodiment-6
- source: US9880396B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.385
- f_number: 2
- half_field_deg: 89.58
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 2.385 mm at f/2,
with a half field of 89.58 degrees.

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
- Half field: 89.576 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.26678 | 1.505872 | 1.565 / 58 | element 1, asphere |
| 2 | 5.32758 | 2.619963 | air | asphere |
| 3 | 25.54656 | 1.320703 | 1.565 / 58 | element 2, asphere |
| 4 | 3.2825 | 2.059108 | air | asphere |
| 5 | 7.35681 | 8.663506 | 1.65 / 21.4 | element 3, asphere |
| 6 | 9.55272 | 0.501613 | air | asphere |
| 7 | infinity | 0.312658 | air | stop |
| 8 | 29.79553 | 1.277536 | 1.565 / 58 | element 4, asphere |
| 9 | -4.87874 | 0.898407 | air | asphere |
| 10 | 6.3911 | 6.204709 | 1.565 / 58 | element 5, asphere |
| 11 | -4.22352 | 0.182002 | air | asphere |
| 12 | -3.61948 | 1.491041 | 1.65 / 21.4 | element 6, asphere |
| 13 | -6.88343 | 0.5 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 1.612883 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.43783 | 1.73036E-06 | -2.02025E-08 | -1.72149E-10 | 5.85979E-14 |
| 2 | -0.333865 | -1.09851E-03 | 6.52802E-06 | 4.69846E-08 | -2.38223E-09 |
| 3 | 13.0911 | 1.82361E-04 | 1.15653E-07 | -7.88822E-08 | 2.18248E-09 |
| 4 | -0.45962 | 3.09985E-04 | -8.35597E-07 | -2.57337E-06 | -5.54646E-08 |
| 5 | -1.06663 | -9.89965E-05 | 1.55519E-05 | -1.64645E-06 | -1.02057E-09 |
| 6 | 10.681 | 4.45843E-03 | -2.18531E-04 | 6.28416E-05 | -9.38923E-06 |
| 8 | 50 | 4.7737E-03 | -1.68577E-04 | -6.98609E-05 | 5.67174E-06 |
| 9 | -0.084301 | 5.21698E-04 | -2.6495E-04 | -9.75114E-06 | -2.69184E-06 |
| 10 | -0.315162 | -1.96374E-04 | -1.58139E-04 | 1.10971E-05 | -1.02464E-06 |
| 11 | -0.0016 | -7.29324E-04 | 4.41141E-05 | 6.77176E-06 | 3.50567E-07 |
| 12 | -0.135184 | 3.53587E-04 | 5.43177E-05 | 8.02835E-06 | 9.25742E-07 |
| 13 | -10.3671 | 1.36795E-03 | 1.79739E-05 | -2.19567E-06 | 3.59899E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.385 | mm | 0.00954 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.0863 | mm | 0.0807 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.79108 | mm | 0.0543 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.0579 | mm | 0.152 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.4966 | mm | 0.06 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.68992 | mm | 0.0455 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -14.2174 | mm | 0.114 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 19.2767): patent's element focal length is at the 555
  nm reference; the printed index 1.65 is the d-line value.
