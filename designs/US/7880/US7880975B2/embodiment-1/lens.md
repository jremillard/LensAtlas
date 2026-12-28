# Zoom lens, 11 elements, 4.92 to 127.52 mm, f/2.54 to 5.64

- lens: US7880975B2/embodiment-1
- source: US7880975B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.92 to 127.52
- f_number: 2.54 to 5.64
- half_field_deg: 37.89 to 1.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging device having same". It
has 11 elements and 6 aspheric surfaces. The focal length is 4.92 to 127.52 mm at f/2.54 to 5.64,
with a half field of 37.89 to 1.72 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d17 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.92 | 2.54 | 37.89 | 0.85 | 22.29 | 10.82 | 6.26 | 5.82 |
| 2 | 12.34 | 3.52 | 17.25 | 11.48 | 15.8 | 2.91 | 10.04 | 8.89 |
| 3 | 127.52 | 5.64 | 1.72 | 28.25 | 0.65 | 1.16 | 26.39 | 0.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.354 | 1.7 | 1.84666 / 23.9 | element 1 |
| 2 | 36.789 | 5.79 | 1.43875 / 95 | element 2 |
| 3 | -365.826 | 0.1 | air |  |
| 4 | 29.485 | 4.81 | 1.618 / 63.3 | element 3, asphere |
| 5 | 231.881 | d5 | air |  |
| 6 | -111.48 | 1 | 2.0033 / 28.3 | element 4, asphere |
| 7 | 9.244 | 3.64 | air | asphere |
| 8 | -17.15 | 0.9 | 1.62041 / 60.3 | element 5 |
| 9 | 13.623 | 0 | air |  |
| 10 | 13.623 | 1.92 | 1.92286 / 18.9 | element 6 |
| 11 | -132.561 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.374 | 3.49 | 1.801 / 35 | element 7, asphere |
| 14 | 405.249 | 0.7 | air |  |
| 15 | 40.401 | 0.6 | 2.0033 / 28.3 | element 8, asphere |
| 16 | 4.573 | 2.83 | 1.497 / 81.5 | element 9 |
| 17 | infinity | d17 | air |  |
| 18 | 23.251 | 1.87 | 1.83481 / 42.7 | element 10, asphere |
| 19 | -16.973 | 0.5 | 1.84666 / 23.9 | element 11 |
| 20 | -65.64 | d20 | air |  |
| 21 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 22 | infinity | 3.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0.206781 | -1.88626E-06 | -3.06976E-09 | 4.86779E-13 | -8.96638E-15 |
| 6 | 169.656 | -8.87159E-05 | 7.53209E-06 | -1.17061E-07 | 6.795E-10 |
| 7 | 0.843206 | -3.10567E-04 | 3.13866E-06 | 2.25259E-07 | -6.66218E-09 |
| 13 | -1.09108 | 2.16722E-04 | 2.10787E-06 | -3.495E-08 | -1.79005E-09 |
| 15 | -176.434 | 2.98374E-04 | -1.23138E-05 | 5.76075E-07 | -1.05209E-09 |
| 18 | 3.36325 | -1.60088E-05 | -9.53894E-07 | 3.38021E-08 | -3.27966E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.92 | mm | 0.0197 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.86 | mm | 0.0394 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.89 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.34 | mm | 0.0494 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 12.93 | mm | 0.0517 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.25 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 127.52 | mm | 0.51 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.13 | mm | 0.0638 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.72 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 3.51743): the printed height is that without distortion.
