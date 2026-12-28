# Zoom lens, 8 elements, 3.69 to 24.5 mm, f/2.88 to 6.08

- lens: US8988782B2/example-6
- source: US8988782B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.69 to 24.5
- f_number: 2.88 to 6.08
- half_field_deg: 41.81 to 8.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 8 elements and 6 aspheric surfaces. The focal length is 3.69 to 24.5 mm
at f/2.88 to 6.08, with a half field of 41.81 to 8.99 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 3.69 | 2.88 | 41.81 | 17.73 | 0.83 | 1.68 | 4.29 |
| 2 | 13.5 | 4.48 | 16.01 | 2.43 | 9.61 | 3.13 | 4.52 |
| 3 | 24.5 | 6.08 | 8.99 | 0.55 | 13.02 | 11.61 | 3.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1015.039 | 0.7 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 4.629 | 1.92 | air | asphere |
| 3 | 9.889 | 1.4 | 2.14352 / 17.8 | element 2 |
| 4 | 18.478 | d4 | air |  |
| 5 | infinity | -0.3 | air |  |
| 6 | 6.7 | 1.82 | 1.83441 / 37.3 | element 3, asphere |
| 7 | -626.225 | 0.2 | air | asphere |
| 8 | 7.125 | 0.89 | 1.497 / 81.5 | element 4 |
| 9 | 22.737 | 0.4 | 1.92286 / 20.9 | element 5 |
| 10 | 4.98 | 1.2 | air |  |
| 11 | -27.503 | 1.06 | 1.55332 / 71.7 | element 6 |
| 12 | -5.989 | 0.5 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 39.108 | 0.7 | 1.48749 / 70.2 | element 7 |
| 15 | 10.54 | d15 | air |  |
| 16 | 20.962 | 1.58 | 1.58313 / 59.4 | element 8 |
| 17 | -32.147 | d17 | air | asphere |
| 18 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 20849.6 | -2.05393E-04 | 4.1729E-06 | -5.54194E-08 | 4.67122E-11 |
| 2 | -1.68876 | 8.09243E-04 | -1.63884E-05 | 3.25982E-07 | -6.99092E-09 |
| 6 | -0.278645 | -2.45568E-04 | -1.28484E-05 | 1.89186E-06 | -2.43697E-07 |
| 7 | 26221.5 | 4.44292E-04 | -7.14736E-06 | 1.35959E-06 | -2.64464E-07 |
| 12 | 0.106035 | -1.55777E-04 | -1.73352E-05 | 2.91267E-07 | -1.21241E-07 |
| 17 | 12.5668 | 3.01186E-04 | -1.29691E-05 | 5.37167E-07 | -8.76865E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.69 | mm | 0.0148 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.97 | mm | 0.0199 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.81 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 13.5 | mm | 0.054 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.19 | mm | 0.0208 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.01 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 24.5 | mm | 0.098 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.77 | mm | 0.0151 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.99 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.90241), `ih_3` (calculated 3.99805): the printed height
  is that without distortion.
