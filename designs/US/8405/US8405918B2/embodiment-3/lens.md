# Zoom lens, 6 elements, 5.15 to 21.06 mm, f/3.05 to 6.86

- lens: US8405918B2/embodiment-3
- source: US8405918B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 21.06
- f_number: 3.05 to 6.86
- half_field_deg: 39.17 to 10.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 6 aspheric surfaces. The focal length is 5.15 to 21.06 mm at f/3.05 to 6.86, with a half field
of 39.17 to 10.38 degrees. The table gives 3 positions.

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
| 1 | 5.15 | 3.05 | 39.17 | 15.318 | 4.084 | 2.978 |
| 2 | 10.41 | 4.33 | 20.57 | 5.671 | 9.574 | 2.531 |
| 3 | 21.06 | 6.86 | 10.38 | 0.7 | 19.508 | 2.156 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -372.44 | 0.6 | 1.64 / 60.2 | element 1 |
| 2 | 6.3209 | 2.115 | air |  |
| 3 | 10.8782 | 1.52 | 1.63219 / 23 | element 2, asphere |
| 4 | 19.0713 | d4 | air | asphere |
| 5 | infinity | -0.3 | air | stop |
| 6 | 5.248 | 2.521 | 1.88047 / 40.1 | element 3 |
| 7 | -6.8961 | 0.7 | 1.75211 / 25.1 | element 4 |
| 8 | 6.572 | 0.7 | air |  |
| 9 | 6.6271 | 0.663 | 1.5247 / 56.2 | element 5, asphere |
| 10 | 5.8709 | d10 | air | asphere |
| 11 | 33.233 | 1.6 | 1.5247 / 56.2 | element 6, asphere |
| 12 | -12.8449 | d12 | air | asphere |
| 13 | infinity | 0.1 | 1.45847 / 67.8 |  |
| 14 | infinity | 0 | air |  |
| 15 | infinity | 0.5 | 1.56883 / 56 |  |
| 16 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | -1.52102E-04 | -5E-06 | 4.609524E-08 | -7.22871E-09 |
| 4 | -1 | -4.08076E-04 | -4E-06 | -1.766526E-07 | -3.566716E-09 |
| 9 | -1 | -6.1747E-03 | -6.51564E-04 | 6.3E-05 | -7E-06 |
| 10 | -1 | -2.58122E-03 | -4.20533E-04 | 6.5E-05 | -3E-06 |
| 11 | -1 | 6.77123E-04 | -1.07281E-04 | 7E-06 | -1.367443E-07 |
| 12 | -1 | 1.33929E-03 | -1.53386E-04 | 9E-06 | -1.775684E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.17 deg, position 1 | 0 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 10.41 | mm | 0.0416 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 21.06 | mm | 0.0842 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
