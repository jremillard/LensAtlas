# Zoom lens, 16 elements, 82.4 to 388.4 mm, f/4.6 to 5.8

- lens: US8081390B2/example-6
- source: US8081390B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.4 to 388.4
- f_number: 4.6 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus provided with the variable magnification optical system and method for manufacturing
variable magnification optical system". It has 16 elements with spherical surfaces only. The focal
length is 82.4 to 388.4 mm at f/4.6 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 18 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d20 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 82.4 | 4.6 | not given | 4.13 | 20.88 | 11.25 | 50.33 | 27.63 | 41.009724 |
| 2 | 200 | 5.8 | not given | 45.96 | 11.96 | 20.17 | 36.67 | 17.32 | 64.96358 |
| 3 | 388.4 | 5.8 | not given | 66.11 | 2.1 | 30.03 | 40.91 | 3.81 | 74.231404 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 239.8352 | 3.6 | 1.79504 / 28.7 | element 1 |
| 2 | 115.2026 | 9.5 | 1.49782 / 82.6 | element 2 |
| 3 | -252.5673 | 0.2 | air |  |
| 4 | 84.0283 | 7.7 | 1.49782 / 82.6 | element 3 |
| 5 | 371.7031 | d5 | air |  |
| 6 | -266.4667 | 1.8 | 1.83481 / 42.7 | element 4 |
| 7 | 72.9431 | 4 | air |  |
| 8 | -335.3573 | 1.7 | 1.72916 / 54.7 | element 5 |
| 9 | 37.6276 | 5 | 1.7847 / 26.3 | element 6 |
| 10 | -314.5027 | 5.2 | air |  |
| 11 | -64.3696 | 2 | 1.734 / 51.5 | element 7 |
| 12 | 302.4627 | d12 | air |  |
| 13 | 77.3663 | 5.5 | 1.60311 / 60.7 | element 8 |
| 14 | -205.5291 | 0.2 | air |  |
| 15 | 174.276 | 5.2 | 1.49782 / 82.6 | element 9 |
| 16 | -54.2264 | 2 | 1.80809 / 22.8 | element 10 |
| 17 | -77.9537 | 1.6 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | -40.0175 | 2.5 | 1.48749 / 70.5 | element 11 |
| 20 | -66.2219 | d20 | air |  |
| 21 | 161.3373 | 2.9 | 1.48749 / 70.5 | element 12 |
| 22 | -94.9495 | 0.2 | air |  |
| 23 | 57.8327 | 5.1 | 1.48749 / 70.5 | element 13 |
| 24 | -51.4556 | 1.5 | 1.80518 / 25.4 | element 14 |
| 25 | -132.5543 | d25 | air |  |
| 26 | -136.8248 | 4 | 1.80518 / 25.4 | element 15 |
| 27 | -28.2489 | 1.4 | 1.795 / 45.3 | element 16 |
| 28 | 60.3266 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.4 | mm | 0.33 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 388.4 | mm | 1.55 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.00 | mm | 0.164 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 64.97 | mm | 0.26 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.24 | mm | 0.297 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the spaces also for two ways to focus on a near object. This file has the values
  for infinity.
- Table 17 prints 388.2 for the longest focal length, the table of the lens 388.4. The spaces give
  388.4.
