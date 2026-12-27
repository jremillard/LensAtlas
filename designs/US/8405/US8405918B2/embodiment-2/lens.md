# Zoom lens, 6 elements, 5.15 to 21.3 mm, f/3.03 to 6.83

- lens: US8405918B2/embodiment-2
- source: US8405918B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 21.3
- f_number: 3.03 to 6.83
- half_field_deg: 39.24 to 10.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 6 aspheric surfaces. The focal length is 5.15 to 21.3 mm at f/3.03 to 6.83, with a half field of
39.24 to 10.24 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.03 | 39.24 | 15.331 | 4.096 | 2.991 |
| 2 | 10.47 | 4.32 | 20.49 | 5.77 | 9.719 | 2.383 |
| 3 | 21.3 | 6.83 | 10.24 | 0.7 | 19.557 | 2.161 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -380.913 | 0.6 | 1.618 / 63.4 | element 1 |
| 2 | 6.1919 | 2 | air |  |
| 3 | 10.3116 | 1.52 | 1.63219 / 23 | element 2, asphere |
| 4 | 16.8852 | d4 | air | asphere |
| 5 | infinity | -0.3 | air | stop |
| 6 | 5.2099 | 2.409 | 1.88047 / 40.1 | element 3 |
| 7 | -7.0047 | 0.7 | 1.75211 / 25.1 | element 4 |
| 8 | 6.6469 | 0.75 | air |  |
| 9 | 6.7227 | 0.603 | 1.5247 / 56.2 | element 5, asphere |
| 10 | 5.9704 | d10 | air | asphere |
| 11 | 41.7827 | 1.6 | 1.5247 / 56.2 | element 6, asphere |
| 12 | -12.1076 | d12 | air | asphere |
| 13 | infinity | 0.1 | 1.45847 / 67.8 |  |
| 14 | infinity | 0 | air |  |
| 15 | infinity | 0.5 | 1.56883 / 56 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | -2.47446E-04 | -6E-06 | 1.077737E-07 | -6.25208E-09 |
| 4 | -1 | -5.13693E-04 | -7E-06 | 2.075475E-08 | -6.430719E-09 |
| 9 | -1 | -6.36161E-03 | -6.21333E-04 | 5.5E-05 | -5E-06 |
| 10 | -1 | -2.74547E-03 | -3.86644E-04 | 5.9E-05 | -1E-06 |
| 11 | -1 | 6.09391E-04 | -1.41841E-04 | 1E-05 | -1.990406E-07 |
| 12 | -1 | 1.32434E-03 | -2.00129E-04 | 1.3E-05 | -2.541522E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.24 deg, position 1 | 0 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.47 | mm | 0.0419 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 21.3 | mm | 0.0852 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
