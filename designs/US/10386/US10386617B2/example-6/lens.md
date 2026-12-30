# Camera lens, 21 elements, 397.04 mm, f/4.08

- lens: US10386617B2/example-6
- source: US10386617B2
- example: Example 6, in text.md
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
| 1 | 211.558 | 10.7 | 1.48749 / 70.23 | element 1 |
| 2 | -8057.967 | 57.52 | air |  |
| 3 | 84.86 | 11.9 | 1.48749 / 70.23 | element 2 |
| 4 | 266.991 | 0.2 | 1.63387 / 23.38 | element 3 |
| 5 | 271.245 | 0 | 1001.00000 / -3.45 | asphere, diffractive layer |
| 6 | 271.251 | 0.2 | 1.69534 / 36.44 | element 4 |
| 7 | 270.593 | 43.87 | air |  |
| 8 | -1517.345 | 3.2 | 1.68893 / 31.07 | element 5 |
| 9 | 55.75 | 10.3 | 1.48749 / 70.23 | element 6 |
| 10 | -325.599 | 3.11 | air |  |
| 11 | 58.912 | 8.53 | 1.51633 / 64.14 | element 7 |
| 12 | -3194.168 | 2.8 | 1.72342 / 37.95 | element 8 |
| 13 | 49.278 | 5.23 | air |  |
| 14 | 61.445 | 10 | 1.7552 / 27.51 | element 9 |
| 15 | -60.399 | 2.65 | 1.7495 / 35.28 | element 10 |
| 16 | 156.687 | 4 | air |  |
| 17 | infinity | 19 | air | stop |
| 18 | 275.605 | 2.1 | 1.8081 / 22.76 | element 11 |
| 19 | -116.568 | 0.85 | 1.83481 / 42.73 | element 12 |
| 20 | 37.923 | 28.52 | air |  |
| 21 | 32.776 | 1 | 1.92286 / 20.88 | element 13 |
| 22 | 24.27 | 5 | 1.51742 / 52.43 | element 14 |
| 23 | -104.847 | 3.6 | air |  |
| 24 | 323.397 | 3 | 1.8081 / 22.76 | element 15 |
| 25 | -39.947 | 0.9 | 1.6968 / 55.53 | element 16 |
| 26 | 25.407 | 3.94 | air |  |
| 27 | -50.154 | 0.9 | 1.7725 / 49.6 | element 17 |
| 28 | 50.515 | 3.3 | air |  |
| 29 | 59.037 | 6.9 | 1.7552 / 27.51 | element 18 |
| 30 | -22.127 | 2 | 1.92286 / 20.88 | element 19 |
| 31 | -80.94 | 0.2 | air |  |
| 32 | 60.161 | 7.92 | 1.60342 / 38.03 | element 20 |
| 33 | -27.717 | 2.2 | 1.92286 / 20.88 | element 21 |
| 34 | -44.602 | 33.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | 0 | -4.43936E-12 | 4.7151E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 397.04 | mm | 1.59 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 17, 20 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
- The power of the diffractive layer hangs on the third decimal of its two radii, which the patent
  rounds. The focal length is 397.04 as printed, 392.32 with the layer as printed and 396.44 without it. So
  the true power of the layer is not known exactly.
