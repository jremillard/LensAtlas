# Zoom lens, 11 elements, 4.85 to 59.998 mm, f/1.85 to 3.01

- lens: US7616386B2/example-4
- source: US7616386B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 59.998
- f_number: 1.85 to 3.01
- half_field_deg: 28.56 to 2.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image-pickup apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 4.85 to 59.998 mm at f/1.85 to 3.01, with a
half field of 28.56 to 2.52 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8502 | 1.85 | 28.56 | 0.7 | 16.58036 | 4.44365 | 6.6345 |
| 2 | 21.6739 | 2.7 | 6.94 | 12.44849 | 4.83187 | 2.4392 | 8.63895 |
| 3 | 59.9984 | 3.01 | 2.52 | 16.57634 | 0.70402 | 9.28589 | 1.79226 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.34824 | 1.15 | 2.095 / 29.4 | element 1 |
| 2 | 18.89327 | 4.6 | 1.5924 / 68.3 | element 2 |
| 3 | -462.3355 | 0.17 | air |  |
| 4 | 18.19543 | 3.25 | 1.696797 / 55.5 | element 3 |
| 5 | 100.74837 | d5 | air |  |
| 6 | 57.14802 | 0.7 | 1.882997 / 40.8 | element 4 |
| 7 | 5.44873 | 2.3 | air |  |
| 8 | -21.33697 | 0.6 | 1.58913 / 61.1 | element 5 |
| 9 | 12.29605 | 0.68 | air |  |
| 10 | 9.96332 | 1.3 | 1.92286 / 18.9 | element 6 |
| 11 | 25.22782 | d11 | air |  |
| 12 | 8.2164 | 2.2 | 1.6935 / 53.2 | element 7, asphere |
| 13 | 39.96669 | 1.3 | air |  |
| 14 | infinity | 2.2 | air | stop |
| 15 | 17.98871 | 0.6 | 1.808095 / 22.8 | element 8 |
| 16 | 7.32207 | 0.3 | air |  |
| 17 | 16.39284 | 1.7 | 1.583126 / 59.4 | element 9, asphere |
| 18 | -125.78137 | d18 | air |  |
| 19 | 10.7356 | 2.75 | 1.772499 / 49.6 | element 10 |
| 20 | -11.53581 | 0.6 | 1.84666 / 23.9 | element 11 |
| 21 | -61.29131 | d21 | air |  |
| 22 | infinity | 2 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -0.23911 | -6.38329E-05 | -2.20313E-06 | 3.9629E-08 |
| 17 | 1.08967 | -1.77316E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8502 | mm | 0.0194 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.4535 | mm | 0.0338 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 28.56 deg, position 1 | 2.64 | mm | 0.0528 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 21.6739 | mm | 0.0867 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.4579 | mm | 0.0418 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 6.94 deg, position 2 | 2.64 | mm | 0.0528 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 59.9984 | mm | 0.24 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.6112 | mm | 0.03 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.52 deg, position 3 | 2.64 | mm | 0.0528 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.52823), `ih_3` (calculated 2.70058): the printed height
  is that without distortion.
