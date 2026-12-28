# Telephoto lens, 5 elements, 21.3 mm, f/2.95

- lens: US12078787B2/embodiment-6
- source: US12078787B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.3
- f_number: 2.95
- half_field_deg: 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly and
electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 21.3 mm at
f/2.95, with a half field of 9.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.031 | 1.351 | 1.545 / 56.1 | element 1, asphere |
| 2 | -210.987 | 0.748 | air | asphere |
| 3 | infinity | 0.193 | air | stop |
| 4 | 10.599 | 0.653 | 1.566 / 37.4 | element 2, asphere |
| 5 | 40.61 | 0.477 | air | asphere |
| 6 | 10.246 | 1.056 | 1.66 / 20.4 | element 3, asphere |
| 7 | 3.973 | 1.881 | air | asphere |
| 8 | -3.239 | 0.965 | 1.544 / 56 | element 4, asphere |
| 9 | -3.598 | 0.259 | air | asphere |
| 10 | 16.963 | 0.554 | 1.66 / 20.4 | element 5, asphere |
| 11 | 25.283 | 0.5 | air | asphere |
| 12 | infinity | 15 | 1.517 / 64.2 |  |
| 13 | infinity | 2.408 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.28143 | 3.9081E-05 | 1.9875E-05 | -2.9861E-06 | 6.1408E-07 | -3.9595E-08 | 8.9695E-10 |
| 2 | -49.493 | -5.0141E-04 | -4.0391E-06 | 1.4903E-05 | -1.4553E-06 | 5.4476E-08 | -6.9868E-10 |
| 4 | -4.2147 | 9.2278E-04 | -5.9876E-04 | 1.4576E-04 | -1.4586E-05 | 5.071E-07 | -1.3403E-09 |
| 5 | 95.248 | 1.8259E-03 | -6.8478E-04 | 1.5636E-04 | -2.0109E-05 | 1.1693E-06 | -2.318E-08 |
| 6 | -30.778 | -1.1508E-03 | 5.4664E-04 | -1.629E-04 | 1.7482E-05 | -6.6518E-07 | 5.1139E-09 |
| 7 | -1.1712 | -6.9016E-03 | 1.9416E-03 | -5.1397E-04 | 7.4756E-05 | -5.8613E-06 | 2.1502E-07 |
| 8 | -0.1697 | 7.5403E-03 | 1.0116E-03 | -2.8227E-04 | 4.4669E-05 | -3.8125E-06 | 1.6541E-07 |
| 9 | -2.9909 | -1.3659E-03 | 1.066E-03 | -1.8074E-04 | 2.1351E-05 | -1.4034E-06 | 3.8105E-08 |
| 10 | 17.342 | -7.5596E-03 | 7.4992E-04 | 8.6625E-06 | -8.6675E-06 | 6.0991E-07 | -1.4569E-08 |
| 11 | 30.994 | -7.9858E-03 | 7.4109E-04 | 7.5012E-06 | -8.3601E-06 | 6.632E-07 | -1.8387E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.3 | mm | 0.0852 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.23 | mm | 0.114 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 25.14 | mm | 0.201 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.54 | mm | 0.0843 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1146.31 | mm | 9.17 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 76.09 | mm | 0.609 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -1127.51): very weak meniscus, printed -1146.31 vs
  -1127.5 from the rounded table (ill-conditioned).
