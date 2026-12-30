# Laser scanning lens, 5 elements, 100 to 70 mm

- lens: US4917483A/table-8
- source: US4917483A
- example: Table 8, in text.md
- type: laser scanning lens
- elements: 5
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
variable focal length". It has 5 elements with spherical surfaces only. The focal length is 100 to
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

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 100 | not given | 29 | 3.53 | 133.602022 |
| 2 | 70 | not given | not given | 37.77 | 114.189109 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.603 | 4.71 | 1.6 | element 1 |
| 2 | -55.421 | 2.35 | air |  |
| 3 | -46.421 | 2.35 | 1.6 | element 2 |
| 4 | -80.026 | d4 | air |  |
| 5 | -79.012 | 20 | 1.65 | element 3 |
| 6 | -58.09 | 0.59 | air |  |
| 7 | -537.28 | 22 | 1.63 | element 4 |
| 8 | -111.38 | 0.29 | air |  |
| 9 | 219.88 | 13.53 | 1.6 | element 5 |
| 10 | -256.74 | d10 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Table 8 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
