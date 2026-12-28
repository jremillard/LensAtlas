# Zoom lens, 12 elements, 12.25 to 68.59 mm, f/3.9 to 6.1

- lens: US9052496B2/example-2
- source: US9052496B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.25 to 68.59
- f_number: 3.9 to 6.1
- half_field_deg: 42.6 to 9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS IMAGING CORP. from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 10 aspheric surfaces. The focal length is 12.25 to 68.59 mm at f/3.9
to 6.1, with a half field of 42.6 to 9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.25 | 3.9 | 42.6 | 0.5 | 4.542 | 4.582 | 1.207 | 3.331 |
| 2 | 28.009 | 5.5 | 21.15 | 8.277 | 3.373 | 1 | 3.342 | 17.478 |
| 3 | 68.59 | 6.1 | 9 | 28.177 | 1 | 1 | 3.917 | 24.558 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.384 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 32.017 | 4.9 | 1.618 / 63.33 | element 2 |
| 3 | 113.477 | 0.1 | air |  |
| 4 | 41.622 | 3.2 | 1.618 / 63.33 | element 3 |
| 5 | 107.616 | d5 | air |  |
| 6 | 42.933 | 1.2 | 1.883 / 40.76 | element 4 |
| 7 | 8.036 | 5.427 | air |  |
| 8 | -15.59 | 1.1 | 1.72903 / 54.04 | element 5, asphere |
| 9 | 24.516 | 0.1 | air | asphere |
| 10 | 42.804 | 1.8 | 1.94595 / 17.98 | element 6 |
| 11 | -42.208 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 9.509 | 3 | 1.59201 / 67.02 | element 7, asphere |
| 14 | 115.899 | 0.432 | air | asphere |
| 15 | 12.583 | 5.332 | 1.497 / 81.54 | element 8 |
| 16 | -8.327 | 0.7 | 1.90366 / 31.32 | element 9 |
| 17 | -70.18 | 0.1 | air |  |
| 18 | 31.798 | 1.6 | 1.6935 / 53.18 | element 10, asphere |
| 19 | -79.446 | d19 | air | asphere |
| 20 | -38.464 | 0.8 | 1.53071 / 55.69 | element 11, asphere |
| 21 | 23.597 | d21 | air | asphere |
| 22 | -60.763 | 4.832 | 1.53071 / 55.69 | element 12, asphere |
| 23 | -17.021 | 13.898 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -9.4455E-04 | 4.279E-05 | -1.4902E-06 | 2.5533E-08 |
| 9 | 0 | -9.3512E-04 | 4.6723E-05 | -1.7357E-06 | 3.248E-08 |
| 13 | 0 | 6.5524E-06 | -4.2717E-07 | -2.2891E-08 | 3.4152E-10 |
| 14 | 0 | 3.5768E-07 | -2.1268E-06 | -4.9995E-08 | 8.9886E-10 |
| 18 | 0 | -3.2477E-05 | -6.2036E-06 | -1.488E-07 | -3.8629E-10 |
| 19 | 0 | 3.958E-04 | -8.1836E-08 | -1.7631E-07 | 2.3699E-09 |
| 20 | 0 | 4.3981E-04 | -5.8985E-06 | -3.2607E-07 | 7.6928E-09 |
| 21 | 0 | 4.9199E-04 | -7.8843E-06 | -2.6016E-07 | 6.5765E-09 |
| 22 | 0 | -2.7596E-06 | 2.8738E-08 | 3.1392E-09 | -2.1852E-11 |
| 23 | 0 | 3.2459E-05 | -3.004E-07 | 5.9187E-09 | -2.6451E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.25 | mm | 0.049 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.898 | mm | 0.0556 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.6 deg, position 1 | 10.11 | mm | 0.202 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 28.009 | mm | 0.112 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.898 | mm | 0.0556 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 68.59 | mm | 0.274 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.898 | mm | 0.0556 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
