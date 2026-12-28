# Zoom lens, 10 elements, 5.74 to 32.95 mm, f/3.01 to 6.85

- lens: US7423810B2/embodiment-9
- source: US7423810B2
- example: Embodiment 9, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.74 to 32.95
- f_number: 3.01 to 6.85
- half_field_deg: 30.43 to 5.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, lens
barrel, imaging device and camera". It has 10 elements and 3 aspheric surfaces. The focal length is
5.74 to 32.95 mm at f/3.01 to 6.85, with a half field of 30.43 to 5.52 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.74 | 3.01 | 30.43 | 0.8 | 22.523 | 4.084 | 5.247 | 1.10991 |
| 2 | 13.76 | 4.27 | 12.88 | 10.5 | 13.899 | 14.809 | 3.128 | 1.040884 |
| 3 | 32.95 | 6.85 | 5.52 | 13.956 | 1.4 | 28.879 | 1.572 | 1.118901 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.086 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 24.017 | 3.874 | 1.72916 / 54.7 | element 2 |
| 3 | 1954.763 | d3 | air |  |
| 4 | 74.915 | 1 | 1.834 / 37.3 | element 3 |
| 5 | 8.337 | 3.931 | air |  |
| 6 | -47.553 | 11 | 1.58913 / 61.3 | element 4 |
| 7 | -58.305 | 0 | air |  |
| 8 | -58.305 | 0.8 | 1.8047 / 41 | element 5 |
| 9 | 23.245 | 0.792 | air | asphere |
| 10 | 27.601 | 2.3 | 1.84666 / 23.8 | element 6 |
| 11 | -54.051 | d11 | air |  |
| 12 | infinity | 0.9 | air | stop |
| 13 | 7.671 | 1.8 | 1.72916 / 54.7 | element 7 |
| 14 | 43.205 | 1.619 | air |  |
| 15 | 8.099 | 1.9 | 1.66547 / 55.2 | element 8, asphere |
| 16 | 35.395 | 0.7 | 1.84666 / 23.8 | element 9 |
| 17 | 4.894 | d17 | air |  |
| 18 | 10.112 | 1.791 | 1.66547 / 55.2 | element 10, asphere |
| 19 | 118.498 | d19 | air |  |
| 20 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -5.08E-05 | 9.81E-07 | -4.41E-08 | 6.96E-10 |
| 15 | 0 | -4.05E-04 | 1.04E-05 | -3.41E-06 | 1.69E-07 |
| 18 | 0 | 5.27E-05 | 7.1E-06 | -4.43E-07 | 1.03E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.74 | mm | 0.023 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 13.76 | mm | 0.055 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 32.95 | mm | 0.132 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
