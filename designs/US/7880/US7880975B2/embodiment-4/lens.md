# Zoom lens, 13 elements, 4.97 to 126 mm, f/2.51 to 5.6

- lens: US7880975B2/embodiment-4
- source: US7880975B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.97 to 126
- f_number: 2.51 to 5.6
- half_field_deg: 37.63 to 1.74
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging device having same". It
has 13 elements and 6 aspheric surfaces. The focal length is 4.97 to 126 mm at f/2.51 to 5.6, with a
half field of 37.63 to 1.74 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d18 | d22 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.97 | 2.51 | 37.63 | 0.92 | 20.68 | 10.02 | 4.51 | 6.22 | 1 |
| 2 | 12.78 | 3.51 | 16.68 | 11.67 | 13.71 | 2.41 | 8.04 | 8.15 | 2.28 |
| 3 | 126 | 5.6 | 1.74 | 28.86 | 0.47 | 0.5 | 24.6 | 1 | 0.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.784 | 1.7 | 1.84666 / 23.9 | element 1 |
| 2 | 37.001 | 5.84 | 1.43875 / 95 | element 2 |
| 3 | -388.123 | 0.1 | air |  |
| 4 | 29.876 | 4.92 | 1.618 / 63.3 | element 3, asphere |
| 5 | 233.561 | d5 | air |  |
| 6 | -98.433 | 1 | 2.0033 / 28.3 | element 4, asphere |
| 7 | 9.31 | 3.59 | air | asphere |
| 8 | -17.835 | 0.9 | 1.62041 / 60.3 | element 5 |
| 9 | 13.531 | 0 | air |  |
| 10 | 13.531 | 1.91 | 1.92286 / 18.9 | element 6 |
| 11 | -134.564 | d11 | air |  |
| 12 | infinity | 0.45 | air | stop |
| 13 | infinity | d13 | air |  |
| 14 | 7.377 | 3.5 | 1.801 / 35 | element 7, asphere |
| 15 | 413.99 | 0.7 | air |  |
| 16 | 41.627 | 0.6 | 2.0033 / 28.3 | element 8, asphere |
| 17 | 4.613 | 2.9 | 1.497 / 81.5 | element 9 |
| 18 | infinity | d18 | air |  |
| 19 | infinity | 0 | air |  |
| 20 | 22.498 | 1.98 | 1.83481 / 42.7 | element 10, asphere |
| 21 | -13.537 | 0.5 | 1.84666 / 23.9 | element 11 |
| 22 | -51.406 | d22 | air |  |
| 23 | -26.164 | 0.36 | 1.6223 / 53.2 | element 12 |
| 24 | 41.529 | 1 | 1.84666 / 23.8 | element 13 |
| 25 | -73.346 | d25 | air |  |
| 26 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 27 | infinity | 1.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0.0752034 | -1.16875E-06 | -2.05357E-09 | 9.48576E-13 | -4.90152E-15 |
| 6 | 132.531 | -8.38834E-05 | 7.62158E-06 | -1.18917E-07 | 6.9366E-10 |
| 7 | 0.823986 | -3.05144E-04 | 3.29599E-06 | 2.27809E-07 | -6.48283E-09 |
| 14 | -1.18873 | 2.41591E-04 | 1.8587E-06 | -3.24702E-08 | -1.94938E-09 |
| 16 | -196.842 | 3.03909E-04 | -1.26447E-05 | 6.04723E-07 | -1.56082E-09 |
| 20 | 1.52007 | -1.35608E-06 | -6.49901E-07 | 2.67182E-08 | -1.23379E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.97 | mm | 0.0199 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.13 | mm | 0.0125 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.63 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.78 | mm | 0.0511 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.41 | mm | 0.0176 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.68 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 126 | mm | 0.504 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.45 | mm | 0.063 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.74 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_1` (calculated 3.14364): BF 3.13 vs 3.144 calculated; rounding of the
  two-decimal zoom spaces.
- **Doubtful values** `ih_1` (calculated 3.51324), `ih_3` (calculated 3.90779): the printed height
  is that without distortion.
