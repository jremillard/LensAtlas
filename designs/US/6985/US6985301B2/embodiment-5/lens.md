# Zoom lens, 11 elements, 5.025 mm, f/2.86

- lens: US6985301B2/embodiment-5
- source: US6985301B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.025
- f_number: 2.86
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 11 elements and 4 aspheric
surfaces. The focal length is 5.025 mm at f/2.86, with a half field of 33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.5132 | 10.8 | 1.5254 / 56.25 | element 1, asphere |
| 2 | infinity | 0.5 | air |  |
| 3 | 534.146 | 0.7 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 9 | 2.2 | 1.84666 / 23.78 | element 3 |
| 5 | 25.4736 | 13.09065 | air |  |
| 6 | -26.2943 | 1.5631 | 1.72916 / 54.68 | element 4 |
| 7 | -11.3423 | 0.15 | air |  |
| 8 | 9.2254 | 2.4901 | 1.58313 / 59.38 | element 5, asphere |
| 9 | -14.702 | 0.7 | 1.84666 / 23.78 | element 6 |
| 10 | 83.9613 | 1.08532 | air |  |
| 11 | infinity | 1.4983 | air | stop |
| 12 | -9.216 | 0.7 | 1.51742 / 52.43 | element 7 |
| 13 | 6.5013 | 1.4 | 1.7725 / 49.6 | element 8 |
| 14 | 33.6122 | 6.10582 | air |  |
| 15 | -79.6503 | 1.5971 | 1.72916 / 54.68 | element 9 |
| 16 | -12.6716 | 0.15 | air |  |
| 17 | 9.645 | 2.4915 | 1.58313 / 59.38 | element 10, asphere |
| 18 | -21.2876 | 0.7 | 1.84666 / 23.78 | element 11 |
| 19 | 2346.3639 | 3.12918 | air |  |
| 20 | infinity | 1.2231 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.6795 | air |  |
| 22 | infinity | 0.5096 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.9988 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.7982E-04 | -4.3853E-07 | 5.6902E-09 |
| 3 | 0 | -1.3553E-04 | -3.6036E-07 | 2.4619E-09 |
| 8 | 0 | -2.3232E-06 | 7.9862E-08 | 2.5004E-08 |
| 17 | 0 | -8.274E-05 | -2.7423E-05 | 9.8465E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.02489 | mm | 0.0201 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 11, 14, 19 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
