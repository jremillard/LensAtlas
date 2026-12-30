# Camera lens, 20 elements, 397.04 mm, f/4.08

- lens: US10386617B2/example-4
- source: US10386617B2
- example: Example 4, in text.md
- type: camera lens
- elements: 20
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
apparatus including the same". It has 20 elements and one aspheric surface. The focal length is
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
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.072 | 13.1 | 1.48749 / 70.23 | element 1 |
| 2 | -1821.264 | 3.5 | air |  |
| 3 | 80.252 | 12.99 | 1.48749 / 70.23 | element 2 |
| 4 | 191.699 | 0.2 | 1.63387 / 23.38 | element 3 |
| 5 | 191.157 | 0 | 1001.00000 / -3.45 | asphere, diffractive layer |
| 6 | 191.159 | 0.2 | 1.69534 / 36.44 | element 4 |
| 7 | 190.621 | 46.46 | air |  |
| 8 | 125.211 | 3.2 | 1.80518 / 25.42 | element 5 |
| 9 | 40.49 | 9.9 | 1.48749 / 70.23 | element 6 |
| 10 | 240.471 | 0.5 | air |  |
| 11 | 54.046 | 8.7 | 1.48749 / 70.23 | element 7 |
| 12 | -491.637 | 2.8 | 1.883 / 40.76 | element 8 |
| 13 | 35.678 | 7 | 1.8081 / 22.76 | element 9 |
| 14 | 129.83 | 11.77 | air |  |
| 15 | infinity | 16.5 | air | stop |
| 16 | 398.589 | 2.1 | 1.8081 / 22.76 | element 10 |
| 17 | -194.391 | 0.85 | 1.83481 / 42.73 | element 11 |
| 18 | 43.759 | 29.55 | air |  |
| 19 | 43.766 | 1 | 1.92286 / 20.88 | element 12 |
| 20 | 25.888 | 5 | 1.58144 / 40.75 | element 13 |
| 21 | -84.479 | 3.6 | air |  |
| 22 | -3124.458 | 3 | 1.8081 / 22.76 | element 14 |
| 23 | -39.283 | 0.9 | 1.6968 / 55.53 | element 15 |
| 24 | 25.634 | 4.56 | air |  |
| 25 | -53.532 | 0.9 | 1.755 / 52.32 | element 16 |
| 26 | 54.729 | 3.3 | air |  |
| 27 | 60.854 | 7.27 | 1.76182 / 26.52 | element 17 |
| 28 | -20.797 | 2 | 1.92286 / 20.88 | element 18 |
| 29 | -93.992 | 0.2 | air |  |
| 30 | 60.584 | 7.3 | 1.6668 / 33.05 | element 19 |
| 31 | -29.698 | 2.2 | 1.92286 / 20.88 | element 20 |
| 32 | -50.255 | 33.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -6.15645E-13 | 5.26879E-17 | -4.74049E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 397.04 | mm | 1.59 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 15, 18 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
- The power of the diffractive layer hangs on the third decimal of its two radii, which the patent
  rounds. The focal length is 397.04 as printed, 393.15 with the layer as printed and 397.42 without it. So
  the true power of the layer is not known exactly.
