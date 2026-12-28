# Zoom lens, 13 elements, 4.92 to 126.95 mm, f/2.51 to 5.62

- lens: US7880975B2/embodiment-6
- source: US7880975B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.92 to 126.95
- f_number: 2.51 to 5.62
- half_field_deg: 37.9 to 1.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging device having same". It
has 13 elements and 6 aspheric surfaces. The focal length is 4.92 to 126.95 mm at f/2.51 to 5.62,
with a half field of 37.9 to 1.73 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.92 | 2.51 | 37.9 | 0.94 | 21.49 | 9.83 | 2.59 | 1.58 | 5.76 |
| 2 | 11.85 | 3.51 | 17.91 | 10.98 | 15.34 | 2.69 | 7.43 | 1.18 | 7.85 |
| 3 | 126.95 | 5.62 | 1.73 | 29.22 | 0.68 | 1.07 | 4.86 | 18.44 | 0.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.187 | 1.7 | 1.84666 / 23.9 | element 1 |
| 2 | 36.821 | 5.65 | 1.43875 / 95 | element 2 |
| 3 | -712.478 | 0.1 | air |  |
| 4 | 29.655 | 5.14 | 1.618 / 63.3 | element 3, asphere |
| 5 | 269.732 | d5 | air |  |
| 6 | -85.922 | 1 | 2.0033 / 28.3 | element 4, asphere |
| 7 | 9.077 | 3.5 | air | asphere |
| 8 | -20.738 | 0.9 | 1.62041 / 60.3 | element 5 |
| 9 | 13.702 | 1.97 | 1.92286 / 18.9 | element 6 |
| 10 | -127.93 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 7.222 | 3.43 | 1.801 / 35 | element 7, asphere |
| 13 | -617.888 | 0.7 | air |  |
| 14 | 41.286 | 0.6 | 2.0033 / 28.3 | element 8, asphere |
| 15 | 4.543 | 2.76 | 1.497 / 81.5 | element 9 |
| 16 | infinity | d16 | air |  |
| 17 | -84.499 | 0.5 | 1.60738 / 56.8 | element 10 |
| 18 | 37.497 | 1 | 1.84666 / 23.8 | element 11 |
| 19 | 48.818 | d19 | air |  |
| 20 | 17.738 | 3.05 | 1.83481 / 42.7 | element 12, asphere |
| 21 | -10.514 | 0.5 | 1.84666 / 23.9 | element 13 |
| 22 | -42.554 | d22 | air |  |
| 23 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 24 | infinity | 2.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.0241603 | -8.76099E-07 | -1.50853E-09 | 6.91363E-13 | -3.33549E-15 |
| 6 | 98.1564 | -7.71852E-05 | 7.31146E-06 | -1.1898E-07 | 7.21908E-10 |
| 7 | 0.748559 | -3.19709E-04 | 3.32702E-06 | 1.95375E-07 | -6.86119E-09 |
| 12 | -1.17003 | 2.64991E-04 | 2.54344E-06 | -2.45797E-08 | -1.84054E-09 |
| 14 | -192.304 | 2.4645E-04 | -1.44708E-05 | 5.51061E-07 | 1.28868E-09 |
| 20 | 3.56498 | -9.1656E-05 | -1.44839E-06 | 4.03677E-08 | -9.21119E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.92 | mm | 0.0197 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.07 | mm | 0.0363 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.9 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 11.85 | mm | 0.0474 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.16 | mm | 0.0446 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.91 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 126.95 | mm | 0.508 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.69 | mm | 0.0635 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.73 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 3.4794), `ih_3` (calculated 3.91289): the printed height is
  that without distortion.
