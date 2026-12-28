# Zoom lens, 12 elements, 5.92 to 43.77 mm, f/1.64 to 5.35

- lens: US10330901B2/embodiment-2
- source: US10330901B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.92 to 43.77
- f_number: 1.64 to 5.35
- half_field_deg: 59.6 to 6.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens, image pickup apparatus having the
zoom lens and image pickup system having the zoom lens". It has 12 elements and 4 aspheric surfaces.
The focal length is 5.92 to 43.77 mm at f/1.64 to 5.35, with a half field of 59.6 to 6.93 degrees.
The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 5.92 | 1.64 | 59.6 | 47.98 | 2.7 | 1.93 | 9.88 |
| 2 | 13.9 | 2.95 | 22.2 | 30.32 | 12.61 | 15.31 | 4.25 |
| 3 | 43.77 | 5.35 | 6.93 | 3.84 | 39.26 | 15.78 | 3.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.053 | 1.2 | 1.7725 / 49.6 | element 1 |
| 2 | 16.31 | 11.43 | air |  |
| 3 | -46.834 | 1 | 1.59522 / 67.7 | element 2 |
| 4 | 133.274 | 0.12 | air |  |
| 5 | 32.043 | 1.89 | 1.99692 / 16.4 | element 3 |
| 6 | 48.251 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 15.785 | 3.45 | 1.8061 / 40.7 | element 4, asphere |
| 9 | -84.917 | 0.36 | air | asphere |
| 10 | 18.372 | 1.83 | 1.497 / 81.5 | element 5 |
| 11 | 88.817 | 0.5 | 1.85478 / 24.8 | element 6 |
| 12 | 12.308 | 2.72 | air |  |
| 13 | -41.652 | 1.65 | 1.43875 / 94.9 | element 7 |
| 14 | -16.447 | d14 | air |  |
| 15 | -28.81 | 0.5 | 1.58313 / 59.4 | element 8, asphere |
| 16 | 24.957 | 2.32 | air | asphere |
| 17 | -8.515 | 2.01 | 1.883 / 40.8 | element 9 |
| 18 | -9 | d18 | air |  |
| 19 | 21.2 | 3.52 | 1.59522 / 67.7 | element 10 |
| 20 | -119.656 | 0.42 | air |  |
| 21 | 20.121 | 3.38 | 1.7725 / 49.6 | element 11 |
| 22 | -97.773 | 0.55 | 1.95906 / 17.5 | element 12 |
| 23 | 66.677 | d23 | air |  |
| 24 | infinity | 1.75 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.836737 | 1.15443E-05 | 4.49518E-08 | -5.69E-11 | 1.2229E-12 |
| 9 | 0 | 4.15633E-05 | -6.09594E-08 | -5.77203E-12 | 0 |
| 15 | 0 | -1.51065E-04 | 1.86197E-06 | -3.61048E-08 | 0 |
| 16 | 0.148515 | -1.11873E-04 | 1.81963E-06 | -2.50833E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.92 | mm | 0.0237 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 11.44 | mm | 0.0458 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 59.6 deg, position 1 | 5.5 | mm | 0.11 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 13.9 | mm | 0.0556 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.8 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.2 deg, position 2 | 5.5 | mm | 0.11 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 43.77 | mm | 0.175 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.15 | mm | 0.0219 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.93 deg, position 3 | 5.5 | mm | 0.11 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
