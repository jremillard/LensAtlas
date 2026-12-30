# Zoom lens, 8 elements, 1 to 1.40624 mm

- lens: US4294521A/example-3
- source: US4294521A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.40624
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Rear stop type zoom lens". It has 8
elements with spherical surfaces only. The focal length is 1 to 1.40624 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: behind surface 16, at the distance s16 in the table, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | s16 | d16 |
|---|---|---|---|---|
| 1 | 1 | 0.64716 | 0.026095 | 0.958176 |
| 2 | 1.40624 | 0.026095 | 0.196622 | 1.128716 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.27439 | 0.041752 | 1.68893 / 31.1 | element 1 |
| 2 | 2.13568 | 0.107043 | air |  |
| 3 | -2.86159 | 0.036533 | 1.51633 / 64 | element 2 |
| 4 | 2.34037 | 0.058975 | air |  |
| 5 | 10.3721 | 0.085331 | 1.80518 / 25.5 | element 3 |
| 6 | -2.45025 | d6 | air |  |
| 7 | 0.87675 | 0.076459 | 1.62041 / 60.3 | element 4 |
| 8 | 2.6544 | 0.005219 | air |  |
| 9 | 0.54365 | 0.092899 | 1.62041 / 60.3 | element 5 |
| 10 | 1.31794 | 0.005219 | air |  |
| 11 | 0.46186 | 0.076459 | 1.734 / 51.3 | element 6 |
| 12 | 0.96085 | 0.020221 | air |  |
| 13 | 2.50278 | 0.077764 | 1.80518 / 25.5 | element 7 |
| 14 | 0.33498 | 0.05219 | air |  |
| 15 | 20.0732 | 0.039926 | 1.80518 / 25.5 | element 8 |
| 16 | -1.43775 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.40624 | mm | 0.00562 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.95816 | mm | 0.00383 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.128687 | mm | 0.00451 | printed | lens table of Example 3 in text.md |
| f_front | focal length of the front group | surfaces 1 to 6 | -2.26305 | mm | 0.0181 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the iris stands still behind the lens, and both groups move. Its distance from surface 16 is
  printed for the two ends of the zoom range.
- Aperture: the text only says that a lens of 37 to 55 mm for a camera with 35 mm film can be built
  from these examples with f/3.8.
