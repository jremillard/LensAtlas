# Zoom lens, 18 elements, 26.96 to 59.03 mm, f/2.05 to 2.06

- lens: US11513313B2/example-5
- source: US11513313B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26.96 to 59.03
- f_number: 2.05 to 2.06
- half_field_deg: 38.75 to 20.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and camera system". It has 18
elements and 5 aspheric surfaces. The focal length is 26.96 to 59.03 mm at f/2.05 to 2.06, with a
half field of 38.75 to 20.13 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d29 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 26.96 | 2.05 | 38.75 | 4.84 | 16.11 | 5.83 | 1.45 | 26.37 |
| 2 | 38.38 | 2.05 | 29.41 | 15.74 | 8.89 | 2.61 | 1.57 | 32.98 |
| 3 | 59.03 | 2.06 | 20.13 | 29.53 | 2.4 | 0.98 | 1.48 | 40.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.037 | 2.1 | 1.8081 / 22.8 | element 1 |
| 2 | 70.116 | 9.2 | 1.72916 / 54.7 | element 2 |
| 3 | 195.501 | 0.15 | air |  |
| 4 | 57.008 | 8.42 | 1.7725 / 49.6 | element 3 |
| 5 | 142.617 | d5 | air |  |
| 6 | 214.923 | 1.5 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 21.096 | 9.92 | air |  |
| 8 | -47.358 | 0.9 | 1.76385 / 48.5 | element 5 |
| 9 | 25.32 | 8.34 | 1.85478 / 24.8 | element 6 |
| 10 | -50.621 | 2.34 | air |  |
| 11 | -29.869 | 5.59 | 1.51742 / 52.4 | element 7 |
| 12 | -18.475 | 1.2 | 1.883 / 40.8 | element 8 |
| 13 | -41.822 | d13 | air | asphere |
| 14 | infinity | 0.3 | air | stop |
| 15 | 66.026 | 4.12 | 1.72916 / 54.7 | element 9 |
| 16 | 364.26 | 0.15 | air |  |
| 17 | 45.771 | 9.76 | 1.804 / 46.6 | element 10 |
| 18 | -76.427 | 3.63 | air | asphere |
| 19 | -51.795 | 1.5 | 1.738 / 32.3 | element 11 |
| 20 | 27.337 | 8.48 | 1.497 / 81.5 | element 12 |
| 21 | 627.17 | d21 | air |  |
| 22 | 39.19 | 7.32 | 1.43875 / 94.7 | element 13 |
| 23 | -169.944 | 0.15 | air |  |
| 24 | 35.976 | 7.09 | 1.59522 / 67.7 | element 14 |
| 25 | -105.493 | 0.3 | air |  |
| 26 | 87.336 | 1.1 | 1.69895 / 30.1 | element 15 |
| 27 | 30.956 | 5.54 | air |  |
| 28 | -979.971 | 2 | 1.854 / 40.4 | element 16, asphere |
| 29 | 60.597 | d29 | air | asphere |
| 30 | 58.679 | 1.2 | 1.48749 / 70.2 | element 17 |
| 31 | 36.321 | 5.66 | 1.85025 / 30.1 | element 18 |
| 32 | 171.275 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 5.33975E-06 | -4.16853E-09 | 1.2095E-11 | -2.07542E-14 | 2.33792E-17 |
| 13 | 0 | -1.42782E-06 | -2.17995E-09 | -3.8825E-12 | 2.49763E-14 | -4.87268E-17 |
| 18 | 0 | 2.64561E-06 | -1.91946E-09 | -2.0552E-12 | 3.81185E-15 | -1.75514E-18 |
| 28 | 0 | -4.42649E-05 | 1.28218E-07 | -2.04999E-10 | -1.48969E-13 | 7.20523E-16 |
| 29 | 0 | -3.1015E-05 | 1.57698E-07 | -2.81303E-10 | 1.78277E-13 | 1.99011E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26.96 | mm | 0.108 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 26.37 | mm | 0.105 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.75 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 38.38 | mm | 0.154 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.98 | mm | 0.132 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 29.41 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 59.03 | mm | 0.236 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.7 | mm | 0.163 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 20.13 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 20.2638), `ih_2` (calculated 21.069): the printed height is
  that without distortion.
