# Zoom lens, 6 elements, 4.4 to 8.45 mm, f/2.88 to 4.24

- lens: US8891180B2/example-2
- source: US8891180B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.4 to 8.45
- f_number: 2.88 to 4.24
- half_field_deg: 37.78 to 24.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system, and image pickup apparatus
having the same". It has 6 elements and 7 aspheric surfaces. The focal length is 4.4 to 8.45 mm at
f/2.88 to 4.24, with a half field of 37.78 to 24.64 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.88 | 37.78 | 15.25 | 4.4 | 2.85 |
| 2 | 12.55 | 5.14 | 17.16 | 3.44 | 14.05 | 2.61 |
| 3 | 20.9 | 6.08 | 10.5 | 0.89 | 23.7 | 2.38 |
| 4 | 16.7 | 5.65 | 13.06 | 1.85 | 18.87 | 2.49 |
| 5 | 8.45 | 4.24 | 24.64 | 6.53 | 9.23 | 2.73 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.688 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 4.961 | 1.67 | air | asphere |
| 3 | 8.301 | 1.75 | 1.94595 / 18 | element 2 |
| 4 | 15.499 | d4 | air |  |
| 5 | infinity | -0.5 | air |  |
| 6 | 4.557 | 2 | 1.85135 / 40.1 | element 3, asphere |
| 7 | -50.164 | 0.5 | 1.80518 / 25.5 | element 4 |
| 8 | 3.994 | 0.61 | air |  |
| 9 | 12.255 | 1.3 | 1.55332 / 71.7 | element 5, asphere |
| 10 | -10.916 | 0.45 | air | asphere |
| 11 | -30 | d11 | air | stop |
| 12 | 24.74 | 1.4 | 1.58313 / 59.4 | element 6, asphere |
| 13 | -34.752 | d13 | air | asphere |
| 14 | infinity | 1 | 1.51633 / 64.1 |  |
| 15 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 147.969 | -1.15914E-04 | 1.60396E-06 | -5.35164E-09 | -1.61954E-11 | -1.91276E-12 | 0 |
| 2 | -1.01268 | 3.2268E-04 | 5.11104E-06 | -1.74608E-07 | 1.20772E-08 | -1.61077E-10 | 2.49153E-13 |
| 6 | -0.536792 | 2.39786E-04 | -6.81686E-06 | 1.40839E-06 | 0 | 0 | 0 |
| 9 | -20.7615 | 4.20225E-04 | 6.23762E-05 | -1.04938E-05 | 0 | 0 | 0 |
| 10 | -3.05133 | -7.91903E-04 | 8.24169E-05 | -4.83374E-06 | 0 | 0 | 0 |
| 12 | -14.6886 | -5.69748E-05 | 6.29327E-06 | 4.51543E-07 | 0 | 0 | 0 |
| 13 | -231.469 | -5.98676E-04 | 2.77037E-05 | 2.16784E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.51 | mm | 0.018 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.78 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 12.55 | mm | 0.0502 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.27 | mm | 0.0171 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.16 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 20.9 | mm | 0.0836 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.03 | mm | 0.0161 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.5 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_4 | focal length | position 4 | 16.7 | mm | 0.0668 | printed | TABLE-US-00002 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.15 | mm | 0.0166 | printed | TABLE-US-00002 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 13.06 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_5 | focal length | position 5 | 8.45 | mm | 0.0338 | printed | TABLE-US-00002 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.39 | mm | 0.0176 | printed | TABLE-US-00002 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 24.64 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.00066), `ih_5` (calculated 3.75115): the printed height
  is that without distortion.
- **Doubtful values** `bf_3` (calculated 4.06302), `bf_4` (calculated 4.1839): printed BF is d13 +
  1/1.51633 + 1 from rounded data; the paraxial focus differs by about 0.03.
