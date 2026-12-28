# Zoom lens, 7 elements, 6.3 to 30.56 mm, f/2.45 to 6.73

- lens: US8477230B2/example-4
- source: US8477230B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.3 to 30.56
- f_number: 2.45 to 6.73
- half_field_deg: 34.62 to 7.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 7 elements and 6 aspheric surfaces. The focal length
is 6.3 to 30.56 mm at f/2.45 to 6.73, with a half field of 34.62 to 7.12 degrees. The table gives 5
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.3 | 2.45 | 34.62 | 15.21 | 2.08 | 3.08 |
| 2 | 9.13 | 2.99 | 22.795 | 9.69 | 4.83 | 2.73 |
| 3 | 13.67 | 3.84 | 15.2 | 5.66 | 8.83 | 2.13 |
| 4 | 20.41 | 5.02 | 10.375 | 2.57 | 13.78 | 1.84 |
| 5 | 30.56 | 6.73 | 7.115 | 0.3 | 20.87 | 1.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.845 | 0.7 | 1.52542 / 55.78 | element 1, asphere |
| 2 | 11.22 | 0.71 | 1.63494 / 23.22 | element 2 |
| 3 | 40.344 | d3 | air | asphere |
| 4 | infinity | -0.2 | air | stop |
| 5 | 5.421 | 1.76 | 1.7432 / 49.34 | element 3, asphere |
| 6 | -10.915 | 0.1 | air | asphere |
| 7 | 15.57 | 1 | 1.92286 / 18.9 | element 4 |
| 8 | 5.537 | 1.5 | 1.6935 / 53.21 | element 5 |
| 9 | 3.145 | d9 | air | asphere |
| 10 | -48.975 | 2.21 | 1.52542 / 55.78 | element 6 |
| 11 | -6.107 | d11 | air | asphere |
| 12 | -10 | 0.6 | 1.52542 / 55.78 | element 7 |
| 13 | -10 | 0.3 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -2.647 | 2.97954E-04 | -1.7152E-06 | 0 |
| 3 | 0 | 2.90137E-04 | 1.96918E-06 | 0 |
| 5 | -1.432 | 4.58888E-04 | 3.5286E-05 | -2.75236E-06 |
| 6 | 0 | 2.27579E-03 | -9.27755E-05 | 7.10848E-07 |
| 9 | -0.7 | -1.46636E-03 | 2.65673E-04 | 2.19727E-05 |
| 11 | -0.64 | 1.08288E-03 | -2.89123E-05 | 4.34085E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.13 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 9.13 | mm | 0.0365 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.13 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 13.67 | mm | 0.0547 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.13 | mm | 0.00683 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 20.41 | mm | 0.0816 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 1.13 | mm | 0.0102 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 30.56 | mm | 0.122 | printed | TABLE-US-00004 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 1.12 | mm | 0.0153 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses, distance to the image.
- Zoom lens with the five printed positions. The last thickness is the printed 0 in front of the
  image plane.
