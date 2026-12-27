# Zoom lens, 13 elements, 5.05 to 48.54 mm, f/3.95 to 7.04

- lens: US8526116B2/example-15
- source: US8526116B2
- example: Example 15, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.05 to 48.54
- f_number: 3.95 to 7.04
- half_field_deg: 38.91 to 4.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens with bent optical path and image
pickup apparatus using the same". It has 13 elements and 10 aspheric surfaces. The focal length is
5.05 to 48.54 mm at f/3.95 to 7.04, with a half field of 38.91 to 4.58 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d15 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.05 | 3.95 | 38.915 | 0.37 | 13.46 | 11.02 | 3.64 | 1.56 |
| 2 | 14 | 4.29 | 15.505 | 6.66 | 7.17 | 5.82 | 5.58 | 4.82 |
| 3 | 48.54 | 7.04 | 4.575 | 13.3 | 0.51 | 0.48 | 9.69 | 6.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -129.166 | 0.5 | 1.91082 / 35.25 | element 1 |
| 2 | 18.296 | 1.47 | air |  |
| 3 | infinity | 13 | 2.001 / 29.14 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 65.65 | 2.11 | 1.4971 / 81.56 | element 2, asphere |
| 6 | -21.117 | 0.2 | air | asphere |
| 7 | 13.823 | 1.85 | 1.55332 / 71.68 | element 3, asphere |
| 8 | 5692.2 | d8 | air | asphere |
| 9 | -907.669 | 0.4 | 1.85135 / 40.1 | element 4, asphere |
| 10 | 8.467 | 1.62 | air | asphere |
| 11 | -9.091 | 0.39 | 1.59282 / 68.63 | element 5 |
| 12 | 30.439 | 0.2 | air |  |
| 13 | 20.306 | 1.56 | 1.92286 / 20.88 | element 6 |
| 14 | -48.932 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 6.534 | 2.69 | 1.58313 / 59.38 | element 7, asphere |
| 17 | -25.694 | 0.2 | air | asphere |
| 18 | 9.329 | 2.44 | 1.59551 / 39.24 | element 8 |
| 19 | -8.081 | 0.4 | 1.91082 / 35.25 | element 9 |
| 20 | 4.135 | 2.13 | 1.497 / 81.54 | element 10 |
| 21 | -21.153 | d21 | air |  |
| 22 | 23.639 | 1.4 | 1.64769 / 33.79 | element 11 |
| 23 | -7.477 | 0.43 | 1.883 / 40.76 | element 12 |
| 24 | 5.877 | d24 | air |  |
| 25 | 18.883 | 2.43 | 1.53172 / 48.84 | element 13, asphere |
| 26 | -9.202 | 2.37 | air | asphere |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.5 | air |  |
| 29 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -1.24832E-05 | 6.31971E-08 | -8.27908E-09 |
| 6 | 0 | -1.09287E-04 | -2.35334E-08 | -4.30611E-09 |
| 7 | 0 | 3.4623E-05 | 4.65553E-07 | -1.01576E-10 |
| 8 | 0 | 1.58583E-04 | 1.64633E-08 | -5.91667E-09 |
| 9 | 0 | -3.66388E-05 | -5.04628E-07 | -1.15637E-07 |
| 10 | 0 | 2.95952E-05 | 2.25204E-07 | -7.86366E-09 |
| 16 | 0 | -1.64568E-04 | -1.05784E-06 | -2.51354E-08 |
| 17 | 0 | 1.36188E-04 | -5.89279E-07 | 2.03536E-08 |
| 25 | 0 | 3.05336E-04 | -1.69536E-06 | 1.36858E-07 |
| 26 | 0 | 4.24812E-04 | -3.79914E-06 | 2.10868E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.05 | mm | 0.0202 | printed | TABLE-US-00015 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.915 deg, position 1 | 3.53 | mm | 0.0706 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 48.54 | mm | 0.194 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 5.44471). The
  patent means something else, or the number was misread.
