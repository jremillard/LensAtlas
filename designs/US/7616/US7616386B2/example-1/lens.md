# Zoom lens, 11 elements, 5 to 48.3 mm, f/1.85 to 3.01

- lens: US7616386B2/example-1
- source: US7616386B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 48.3
- f_number: 1.85 to 3.01
- half_field_deg: 27.83 to 3.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image-pickup apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 5 to 48.3 mm at f/1.85 to 3.01, with a half
field of 27.83 to 3.13 degrees. The table gives 3 positions.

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
| 1 | 5 | 1.85 | 27.83 | 0.7 | 16.47378 | 4.31536 | 5.25699 |
| 2 | 20.3823 | 2.7 | 7.38 | 12.12237 | 5.05141 | 2.39985 | 7.17251 |
| 3 | 48.2999 | 3.01 | 3.13 | 16.13564 | 1.03814 | 7.2732 | 2.29916 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.94323 | 1.1 | 1.92286 / 20.9 | element 1 |
| 2 | 24.87922 | 3.4 | 1.83 / 59 | element 2 |
| 3 | -311.66846 | 0.17 | air |  |
| 4 | 16.91453 | 2.1 | 1.651597 / 58.6 | element 3 |
| 5 | 29.24701 | d5 | air |  |
| 6 | 63.67081 | 0.7 | 1.882997 / 40.8 | element 4 |
| 7 | 5.89294 | 2.25 | air |  |
| 8 | -21.44479 | 0.6 | 1.603112 / 60.6 | element 5 |
| 9 | 11.64233 | 0.75 | air |  |
| 10 | 10.52093 | 1.3 | 1.92286 / 18.9 | element 6 |
| 11 | 28.99573 | d11 | air |  |
| 12 | 8.44269 | 2.2 | 1.6935 / 53.2 | element 7, asphere |
| 13 | 45.79602 | 1.3 | air |  |
| 14 | infinity | 2.2 | air | stop |
| 15 | 97.99307 | 0.6 | 1.761821 / 26.5 | element 8 |
| 16 | 8.3741 | 0.3 | air |  |
| 17 | 12.47224 | 1.75 | 1.583126 / 59.4 | element 9, asphere |
| 18 | -27.34674 | d18 | air |  |
| 19 | 12.29636 | 2.7 | 1.772499 / 49.6 | element 10 |
| 20 | -12.20927 | 0.6 | 1.84666 / 23.9 | element 11 |
| 21 | -60.76956 | d21 | air |  |
| 22 | infinity | 2 | 1.51633 / 64.1 |  |
| 23 | infinity | 1.71844 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | 0.274483 | -1.79594E-04 | -2.82547E-06 |
| 17 | -2.26672 | 1E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.2944 | mm | 0.0332 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 27.83 deg, position 1 | 2.64 | mm | 0.0528 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 20.3823 | mm | 0.0815 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.2099 | mm | 0.0408 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.38 deg, position 2 | 2.64 | mm | 0.0528 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 48.2999 | mm | 0.193 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.3366 | mm | 0.0241 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.13 deg, position 3 | 2.64 | mm | 0.0528 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.52601): the printed height is that without distortion.
