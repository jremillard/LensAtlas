# Camera lens, 21 elements, 397.04 mm, f/4.08

- lens: US10386617B2/example-1
- source: US10386617B2
- example: Example 1, in text.md
- type: camera lens
- elements: 21
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 397.04
- f_number: 4.08
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Image forming lens system and image pickup
apparatus including the same". It has 21 elements and one aspheric surface. The focal length is
397.04 mm at f/4.08.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive surface is written the way of the patent: as a layer without thickness and with the
  index 1001.00000 and the Abbe number -3.45 (Sweatt model). The small difference of the two radii
  gives its power.

## System

- Object at infinity.
- Stop: not marked. Surface 17 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.684 | 12 | 1.48749 / 70.23 | element 1 |
| 2 | 5575.742 | 25.32 | air |  |
| 3 | 74.21 | 11.84 | 1.48749 / 70.23 | element 2 |
| 4 | 184.307 | 0.2 | 1.63387 / 23.38 | element 3 |
| 5 | 185.848 | 0 | 1001.00000 / -3.45 | asphere, diffractive layer |
| 6 | 185.85 | 0.2 | 1.69534 / 36.44 | element 4 |
| 7 | 185.311 | 39.71 | air |  |
| 8 | 190.956 | 3.2 | 1.90366 / 31.32 | element 5 |
| 9 | 44.154 | 10.3 | 1.65412 / 39.68 | element 6 |
| 10 | 415.129 | 0.4 | air |  |
| 11 | 51.575 | 8.7 | 1.43875 / 94.93 | element 7 |
| 12 | -2153.626 | 2.8 | 1.8 / 29.84 | element 8 |
| 13 | 49.39 | 12.86 | air |  |
| 14 | 60.335 | 8 | 1.7552 / 27.51 | element 9 |
| 15 | -83.97 | 2.7 | 1.83481 / 42.73 | element 10 |
| 16 | 194.944 | 5 | air |  |
| 17 | infinity | 19 | air | stop |
| 18 | 196.959 | 2.1 | 1.8081 / 22.76 | element 11 |
| 19 | -88.327 | 0.85 | 1.83481 / 42.73 | element 12 |
| 20 | 35.066 | 28.6 | air |  |
| 21 | 34.283 | 1 | 1.92286 / 20.88 | element 13 |
| 22 | 28.189 | 5 | 1.51633 / 64.14 | element 14 |
| 23 | -128.509 | 3.6 | air |  |
| 24 | 99.226 | 3 | 1.8081 / 22.76 | element 15 |
| 25 | -48.266 | 0.9 | 1.6968 / 55.53 | element 16 |
| 26 | 22.063 | 5.25 | air |  |
| 27 | -35.194 | 0.9 | 1.734 / 51.47 | element 17 |
| 28 | 69.278 | 3.31 | air |  |
| 29 | 50.978 | 6.95 | 1.738 / 32.26 | element 18 |
| 30 | -24.481 | 2 | 1.92286 / 20.88 | element 19 |
| 31 | -62.809 | 0.2 | air |  |
| 32 | 74.818 | 7.3 | 1.58144 / 40.75 | element 20 |
| 33 | -26.72 | 2.36 | 1.92286 / 20.88 | element 21 |
| 34 | -47.311 | 33.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -2.98432E-12 | 3.80158E-16 | 1.3967E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 397.04 | mm | 1.59 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 17, 20 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
- The power of the diffractive layer hangs on the third decimal of its two radii, which the patent
  rounds. The focal length is 397.04 as printed, 392.96 with the layer as printed and 396.16 without it. So
  the true power of the layer is not known exactly.
