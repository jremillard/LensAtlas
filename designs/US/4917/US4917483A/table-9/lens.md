# Laser scanning lens, 6 elements, 100 to 70 mm

- lens: US4917483A/table-9
- source: US4917483A
- example: Table 9, in text.md
- type: laser scanning lens
- elements: 6
- surfaces: sphere
- materials: constant index
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 70
- f_number: not given
- half_field_deg: 29
- wavelength_um: 0.78
- reading: program

## Description

A laser scanning lens by Minolta Camera Kabushiki Kaisha from the patent "F.theta lens system with
variable focal length". It has 6 elements with spherical surfaces only. The focal length is 100 to
70 mm, with a half field of 29 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.78 um.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 |
|---|---|---|---|---|---|
| 1 | 100 | not given | 29 | 2.33 | 123.564462 |
| 2 | 70 | not given | not given | 16.14 | 100.099428 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.762 | 2.17 | 1.6 | element 1 |
| 2 | -28.701 | 1.33 | air |  |
| 3 | -41.74 | 2.33 | 1.6 | element 2 |
| 4 | -23.835 | 2 | air |  |
| 5 | -37.347 | 2.67 | 1.6 | element 3 |
| 6 | -188.53 | d6 | air |  |
| 7 | -194.24 | 6.67 | 1.65 | element 4 |
| 8 | -50.758 | 0.33 | air |  |
| 9 | 3488.9 | 10 | 1.64 | element 5 |
| 10 | -108.55 | 0.29 | air |  |
| 11 | 332.53 | 10 | 1.73 | element 6 |
| 12 | -326.66 | d12 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Table 9 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 70.6569). The
  patent means something else, or the number was misread.
