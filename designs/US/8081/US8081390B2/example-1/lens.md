# Zoom lens, 17 elements, 82.4 to 388.2 mm, f/4.6 to 5.8

- lens: US8081390B2/example-1
- source: US8081390B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.4 to 388.2
- f_number: 4.6 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus provided with the variable magnification optical system and method for manufacturing
variable magnification optical system". It has 17 elements with spherical surfaces only. The focal
length is 82.4 to 388.2 mm at f/4.6 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 19 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d21 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 82.4 | 4.6 | not given | 3.2 | 23.31 | 4.3 | 41.57 | 28.48 | 42.676388 |
| 2 | 200 | 5.4 | not given | 43.54 | 13.87 | 13.73 | 30.61 | 17.65 | 64.259463 |
| 3 | 388.2 | 5.8 | not given | 61.23 | 2.1 | 25.5 | 34.46 | 3.98 | 73.573438 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 223.6063 | 3.6 | 1.80518 / 25.4 | element 1 |
| 2 | 116.8315 | 9.5 | 1.49782 / 82.6 | element 2 |
| 3 | -249.2338 | 0.2 | air |  |
| 4 | 87.2218 | 7.7 | 1.49782 / 82.6 | element 3 |
| 5 | 455.1351 | d5 | air |  |
| 6 | 211.7845 | 3.8 | 1.80518 / 25.4 | element 4 |
| 7 | 65.6705 | 1.8 | 1.8061 / 40.9 | element 5 |
| 8 | 76.7374 | 4 | air |  |
| 9 | -105.0125 | 1.7 | 1.64 / 60.1 | element 6 |
| 10 | 45.2343 | 3.5 | 1.80384 / 33.9 | element 7 |
| 11 | 223.7133 | 5.2 | air |  |
| 12 | -58.145 | 2 | 1.795 / 45.3 | element 8 |
| 13 | 426.3599 | d13 | air |  |
| 14 | 66.9594 | 5.5 | 1.64 / 60.1 | element 9 |
| 15 | -65.6978 | 0.2 | air |  |
| 16 | 66.8084 | 5.2 | 1.49782 / 82.6 | element 10 |
| 17 | -65.8174 | 2 | 1.7725 / 49.6 | element 11 |
| 18 | 135.7452 | 2.5 | air |  |
| 19 | infinity | d19 | air | stop |
| 20 | -33.5355 | 2.5 | 1.62041 / 60.3 | element 12 |
| 21 | -44.0079 | d21 | air |  |
| 22 | 152.8115 | 5.1 | 1.48749 / 70.5 | element 13 |
| 23 | -31.0088 | 1.5 | 1.80518 / 25.4 | element 14 |
| 24 | -53.8057 | 0.2 | air |  |
| 25 | 60.487 | 2.9 | 1.48749 / 70.5 | element 15 |
| 26 | -551.3152 | d26 | air |  |
| 27 | -112.3121 | 1.4 | 1.795 / 45.3 | element 16 |
| 28 | 24.5333 | 4 | 1.80518 / 25.4 | element 17 |
| 29 | 80.2064 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.4 | mm | 0.33 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 388.2 | mm | 1.55 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.85 | mm | 0.171 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 64.63 | mm | 0.259 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.45 | mm | 0.298 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the spaces also for two ways to focus on a near object. This file has the values
  for infinity.
- **Doubtful values:** `f_3` (calculated 386.14), `bf_1` (42.68), `bf_2` (64.26), `bf_3` (73.57).
  The second lens group has a focal length of -33.21, printed -33.17. All other groups agree. One
  number of surfaces 6 to 13 is a little off: with 1.641 instead of 1.64 for the glass of element 6
  everything fits.
