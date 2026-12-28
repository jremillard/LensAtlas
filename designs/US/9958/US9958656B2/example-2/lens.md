# Wide-angle lens, 17 elements, 6.12 mm, f/2.88

- lens: US9958656B2/example-2
- source: US9958656B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.12
- f_number: 2.88
- half_field_deg: 61.22
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 17 elements and 5 aspheric surfaces. The focal length is 6.12 mm at f/2.88, with a
half field of 61.22 degrees.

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
- Half field: 61.215 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.634 | 2.5 | 1.72916 / 54.68 | element 1 |
| 2 | 24.5 | 6.78 | air |  |
| 3 | 20.723 | 2.8 | 1.497 / 81.54 | element 2, asphere |
| 4 | 7.797 | 11.49 | air | asphere |
| 5 | 21.833 | 1.5 | 1.7432 / 49.29 | element 3, asphere |
| 6 | 11.236 | 9.01 | air | asphere |
| 7 | -26.226 | 1.15 | 1.6968 / 55.53 | element 4 |
| 8 | 36.386 | 0.1 | air |  |
| 9 | 33.087 | 5.3 | 1.90366 / 31.32 | element 5 |
| 10 | -45.561 | 20.36 | air |  |
| 11 | 21.441 | 0.7 | 1.91082 / 35.25 | element 6 |
| 12 | 10.376 | 4.52 | 1.72047 / 34.71 | element 7 |
| 13 | -411.361 | 5.1 | air |  |
| 14 | infinity | 1.1 | air | stop |
| 15 | 27.062 | 2.95 | 1.43875 / 94.93 | element 8 |
| 16 | -22.315 | 1.79 | air |  |
| 17 | -37.733 | 0.7 | 2.00069 / 25.46 | element 9 |
| 18 | 164.295 | 0.45 | air |  |
| 19 | -71.871 | 2.61 | 1.497 / 81.54 | element 10 |
| 20 | -12.386 | 0.21 | air |  |
| 21 | -13.127 | 0.7 | 1.91082 / 35.25 | element 11 |
| 22 | -265.826 | 4.15 | air |  |
| 23 | 14.849 | 2.36 | 1.497 / 81.54 | element 12 |
| 24 | 40.527 | 0.1 | air |  |
| 25 | 17.708 | 0.7 | 1.91082 / 35.25 | element 13 |
| 26 | 10.257 | 4.79 | 1.43875 / 94.93 | element 14 |
| 27 | -158.216 | 0.72 | air |  |
| 28 | 18.186 | 4.47 | 1.84666 / 23.78 | element 15 |
| 29 | -26.928 | 0.1 | air |  |
| 30 | -28.151 | 0.7 | 1.91082 / 35.25 | element 16 |
| 31 | 10.5 | 4.01 | 1.6935 / 53.18 | element 17 |
| 32 | 239.421 | 14.82 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.598 | -4.5081E-05 | 4.11017E-09 | 3.12183E-10 | -7.26913E-13 | 6.17099E-16 |
| 4 | -0.783 | -1.72282E-05 | -4.55398E-07 | -2.39031E-09 | 1.37566E-11 | -2.54458E-14 |
| 5 | -0.374 | -1.57511E-04 | 1.64162E-07 | 2.33326E-09 | -9.2664E-12 | 1.11652E-14 |
| 6 | -4.577 | 1.53644E-04 | -3.33764E-06 | 4.53775E-08 | -2.85248E-10 | 8.14436E-13 |
| 32 | 0 | 1.14461E-04 | 3.01737E-07 | -3.58794E-09 | 5.26034E-11 | -4.61218E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.12 | mm | 0.0245 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 61.215 deg | 10.09 | mm | 0.202 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
