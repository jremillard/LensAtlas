# Wide-angle lens, 16 elements, 6.12 mm, f/2.88

- lens: US9958656B2/example-16
- source: US9958656B2
- example: Example 16, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.12
- f_number: 2.88
- half_field_deg: 61.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using
the same". It has 16 elements and 4 aspheric surfaces. The focal length is 6.12 mm at f/2.88, with a
half field of 61.2 degrees.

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
- Half field: 61.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.821 | 1.75 | 1.816 / 46.62 | element 1 |
| 2 | 23 | 10.201 | air |  |
| 3 | 24.848 | 2 | 1.497 / 81.54 | element 2, asphere |
| 4 | 8.532 | 9.584 | air | asphere |
| 5 | 113.233 | 1.4 | 1.497 / 81.54 | element 3 |
| 6 | 26.615 | 6.852 | air | asphere |
| 7 | -54.245 | 1.15 | 1.91082 / 35.25 | element 4 |
| 8 | 49.559 | 2.58 | air |  |
| 9 | 46.316 | 3.072 | 2.00069 / 25.46 | element 5 |
| 10 | -164.939 | 22.329 | air |  |
| 11 | 23.814 | 0.5 | 1.92286 / 18.9 | element 6 |
| 12 | 11.718 | 3.136 | 1.78472 / 25.68 | element 7 |
| 13 | -534.088 | 2.143 | air |  |
| 14 | infinity | 1.75 | air | stop |
| 15 | 29.472 | 1.851 | 1.43875 / 94.93 | element 8 |
| 16 | -50.433 | 3.858 | air |  |
| 17 | 116.067 | 2.5 | 1.497 / 81.54 | element 9 |
| 18 | -13.561 | 0.344 | air |  |
| 19 | -12.586 | 0.5 | 1.83481 / 42.71 | element 10 |
| 20 | 31.332 | 3.206 | air |  |
| 21 | 42.65 | 1.098 | 1.84666 / 23.78 | element 11 |
| 22 | 34.31 | 0.1 | air |  |
| 23 | 13.565 | 0.65 | 1.74 / 28.3 | element 12 |
| 24 | 9.557 | 3.598 | 1.43875 / 94.93 | element 13 |
| 25 | -182.982 | 0.1 | air |  |
| 26 | 24.499 | 2.893 | 1.80518 / 25.42 | element 14 |
| 27 | -20.831 | 0.623 | air |  |
| 28 | -26.28 | 0.5 | 1.85026 / 32.27 | element 15 |
| 29 | 10.5 | 3.934 | 1.55332 / 71.68 | element 16 |
| 30 | -25.08 | 14.59 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.1667E-06 | -2.0226E-07 | 6.5181E-10 | -6.76E-13 | 0 |
| 4 | -0.7827 | 3.4137E-06 | 1.1615E-07 | -1.0435E-08 | 4.6445E-11 | -6.5411E-14 |
| 6 | -27.7162 | 2.2285E-04 | -2.5634E-06 | 4.3176E-08 | -3.2839E-10 | 1.2321E-12 |
| 30 | 6.345 | 1.4825E-04 | 2.8156E-07 | 1.237E-08 | -3.2638E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.12 | mm | 0.0245 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 61.2 deg | 10.3 | mm | 0.206 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image.
