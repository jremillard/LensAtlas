# Zoom lens, 13 elements, 4.14 to 32.04 mm, f/2.9 to 3.93

- lens: US7256946B2/embodiment-3
- source: US7256946B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.14 to 32.04
- f_number: 2.9 to 3.93
- half_field_deg: 43.1 to 6.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Zoom lens having a wide angle of view and
a high zooming ratio and a camera employing the same". It has 13 elements and 4 aspheric surfaces.
The focal length is 4.14 to 32.04 mm at f/2.9 to 3.93, with a half field of 43.1 to 6.5 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.14 | 2.9 | 43.1 | 1 | 16.819 | 1 | 1.5 | 2.332 | 1.099558 |
| 2 | 11.5 | 3.2 | 17.5 | 14.186 | 5.475 | 1.79 | 6.752 | 3.814 | 1.09839 |
| 3 | 32.04 | 3.93 | 6.5 | 33.13 | 2.066 | 2.535 | 15.163 | 1.757 | 1.098238 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.026 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 35.916 | 4.99 | 1.48749 / 70.2 | element 2 |
| 3 | 611.936 | 0.1 | air |  |
| 4 | 40.655 | 3.03 | 1.497 / 81.5 | element 3 |
| 5 | 104.083 | d5 | air |  |
| 6 | 84.311 | 1.3 | 1.83481 / 42.7 | element 4 |
| 7 | 8.276 | 1.56 | air |  |
| 8 | 10.11 | 1.25 | 1.805 / 40.7 | element 5, asphere |
| 9 | 6.685 | 3.82 | air |  |
| 10 | -18.173 | 2.62 | 1.84666 / 23.8 | element 6 |
| 11 | -7.553 | 1.37 | 1.7725 / 49.6 | element 7 |
| 12 | -35.161 | d12 | air |  |
| 13 | infinity | 0.8 | air | stop in the patent, stop |
| 14 | 8.991 | 4 | 1.5254 / 70.4 | element 8, asphere |
| 15 | -19.349 | 0.1 | air | asphere |
| 16 | 40.392 | 3.04 | 1.497 / 81.5 | element 9 |
| 17 | -9.908 | 2.17 | 1.84666 / 23.8 | element 10 |
| 18 | -13.073 | d18 | air |  |
| 19 | -21.337 | 2.36 | 1.48749 / 70.2 | element 11 |
| 20 | -9.221 | 1.03 | air |  |
| 21 | -7.233 | 1 | 1.83824 / 24.8 | element 12 |
| 22 | 300 | d22 | air | asphere |
| 23 | 19.995 | 2.58 | 1.5168 / 64.2 | element 13 |
| 24 | -17.691 | d24 | air |  |
| 25 | infinity | 1.22 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1 | 2.64228E-04 | 1.57731E-06 | 2.09852E-08 | 5.19983E-10 |
| 14 | -1 | -7.46522E-05 | -7.92592E-06 | 3.71638E-07 | -7.5909E-09 |
| 15 | -1 | 4.3012E-05 | -7.15992E-06 | 3.98935E-07 | -8.02881E-09 |
| 22 | -1 | 4.57512E-04 | -3.7826E-06 | 1.56296E-06 | -7.95595E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.14 | mm | 0.0166 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 11.5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 32.04 | mm | 0.128 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
