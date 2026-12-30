# Camera lens, 21 elements, 397.04 mm, f/4.08

- lens: US10386617B2/example-5
- source: US10386617B2
- example: Example 5, in text.md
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
| 1 | 156.124 | 13.2 | 1.48749 / 70.23 | element 1 |
| 2 | -2886.966 | 8 | air |  |
| 3 | 76.617 | 12.9 | 1.48749 / 70.23 | element 2 |
| 4 | 168.575 | 0.2 | 1.63387 / 23.38 | element 3 |
| 5 | 169.701 | 0 | 1001.00000 / -3.45 | asphere, diffractive layer |
| 6 | 169.703 | 0.2 | 1.69534 / 36.44 | element 4 |
| 7 | 170.852 | 48.08 | air |  |
| 8 | 180.665 | 3.2 | 1.8 / 29.84 | element 5 |
| 9 | 40.697 | 10 | 1.48749 / 70.23 | element 6 |
| 10 | 1084.061 | 0.68 | air |  |
| 11 | 54.271 | 8.69 | 1.51633 / 64.14 | element 7 |
| 12 | -447.828 | 2.8 | 1.8044 / 39.59 | element 8 |
| 13 | 46.351 | 3.7 | air |  |
| 14 | 47.57 | 7 | 1.74077 / 27.79 | element 9 |
| 15 | -115.256 | 1.7 | 1.83481 / 42.73 | element 10 |
| 16 | 133.131 | 5 | air |  |
| 17 | infinity | 18 | air | stop |
| 18 | 577.099 | 2.1 | 1.8081 / 22.76 | element 11 |
| 19 | -145.746 | 0.85 | 1.83481 / 42.73 | element 12 |
| 20 | 42.582 | 29.01 | air |  |
| 21 | 42.464 | 1 | 1.92286 / 20.88 | element 13 |
| 22 | 25.851 | 5 | 1.59551 / 39.24 | element 14 |
| 23 | -83.286 | 3.6 | air |  |
| 24 | 2970.173 | 3 | 1.8081 / 22.76 | element 15 |
| 25 | -35.882 | 0.9 | 1.6968 / 55.53 | element 16 |
| 26 | 27.588 | 3.79 | air |  |
| 27 | -62.07 | 0.9 | 1.804 / 46.58 | element 17 |
| 28 | 44.217 | 3.3 | air |  |
| 29 | 62.869 | 7.04 | 1.76182 / 26.52 | element 18 |
| 30 | -20.662 | 2 | 1.92286 / 20.88 | element 19 |
| 31 | -98.631 | 0.2 | air |  |
| 32 | 55.218 | 7.3 | 1.6398 / 34.46 | element 20 |
| 33 | -27.865 | 2.2 | 1.92286 / 20.88 | element 21 |
| 34 | -45.752 | 33.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -1.79878E-12 | 2.33079E-16 | -1.40368E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 397.04 | mm | 1.59 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 17, 20 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
- The power of the diffractive layer hangs on the third decimal of its two radii, which the patent
  rounds. The focal length is 397.04 as printed, 392.79 with the layer as printed and 398.45 without it. So
  the true power of the layer is not known exactly.
