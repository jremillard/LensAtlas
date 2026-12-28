# Camera lens, 25 elements, 10 mm, f/2.1

- lens: US12782697B2/example-5
- source: US12782697B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 25
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.1
- half_field_deg: 28.81
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It
has 25 elements and one aspheric surface. The focal length is 10 mm at f/2.1, with a half field of
28.81 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.81 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -359.395 | 2.5 | 1.757 / 47.8 | element 1 |
| 2 | 396.597 | 3.49 | air |  |
| 3 | 3117.014 | 2.5 | 1.801 / 35 | element 2 |
| 4 | 428.503 | 10.31 | 1.53775 / 74.7 | element 3 |
| 5 | -298.825 | 0.2 | air |  |
| 6 | 308.225 | 11.09 | 1.43387 / 95.1 | element 4 |
| 7 | -319.836 | 9.01 | air |  |
| 8 | 206.781 | 7.07 | 1.43387 / 95.1 | element 5 |
| 9 | 902.408 | 0.2 | air |  |
| 10 | 165.759 | 8.02 | 1.43387 / 95.1 | element 6 |
| 11 | 654.064 | 0.2 | air |  |
| 12 | 127.264 | 8.35 | 1.43875 / 94.7 | element 7 |
| 13 | 366.196 | 0.48 | air |  |
| 14 | 145.267 | 1 | 1.883 / 40.8 | element 8 |
| 15 | 20.067 | 8.39 | air |  |
| 16 | -71.498 | 0.9 | 1.816 / 46.6 | element 9 |
| 17 | 143.171 | 0.7 | air |  |
| 18 | 64.307 | 6.39 | 1.8081 / 22.8 | element 10 |
| 19 | -50.81 | 4.06 | air |  |
| 20 | -58.234 | 1.5 | 1.816 / 46.6 | element 11 |
| 21 | infinity | 123.36 | air | asphere |
| 22 | -45.236 | 1.3 | 1.72916 / 54.7 | element 12 |
| 23 | 72.15 | 3.8 | 1.84666 / 23.8 | element 13 |
| 24 | 21853.295 | 14.95 | air |  |
| 25 | -222.662 | 4.63 | 1.60738 / 56.8 | element 14 |
| 26 | -52.201 | 0.15 | air |  |
| 27 | 163.221 | 4.62 | 1.51823 / 58.9 | element 15 |
| 28 | -121.111 | 5.61 | air |  |
| 29 | infinity | 1 | air | stop |
| 30 | 40.232 | 8.83 | 1.48749 / 70.2 | element 16 |
| 31 | -88.682 | 1.5 | 1.801 / 35 | element 17 |
| 32 | 337.95 | 0.15 | air |  |
| 33 | 24.493 | 7.82 | 1.48749 / 70.2 | element 18 |
| 34 | 147.581 | 1.5 | 1.883 / 40.8 | element 19 |
| 35 | 22.564 | 39.7 | air |  |
| 36 | 507.251 | 5.75 | 1.57501 / 41.5 | element 20 |
| 37 | -36.972 | 0.2 | air |  |
| 38 | 113.617 | 1.2 | 1.816 / 46.6 | element 21 |
| 39 | 19.51 | 8.03 | 1.51742 / 52.4 | element 22 |
| 40 | -94 | 0.2 | air |  |
| 41 | 26.835 | 5.65 | 1.497 / 81.5 | element 23 |
| 42 | -141.83 | 1.2 | 1.883 / 40.8 | element 24 |
| 43 | 32.898 | 1 | air |  |
| 44 | 19.848 | 2.86 | 1.51742 / 52.4 | element 25 |
| 45 | 34.69 | 3.8 | air |  |
| 46 | infinity | 33 | 1.60859 / 46.4 |  |
| 47 | infinity | 13.2 | 1.5168 / 64.2 |  |
| 48 | infinity | 8.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 21 | -6773710000000000 | -3.77917E-06 | -3.26883E-09 | -1.3112E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 8.9 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 28.81 deg | 5.5 | mm | 0.11 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 5.30975): the printed height is that without distortion.
