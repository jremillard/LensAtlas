# Laser scanning lens, 4 elements, 100 to 50 mm, f/50

- lens: US4917483A/table-5
- source: US4917483A
- example: Table 5, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 50
- f_number: 50
- half_field_deg: 29
- wavelength_um: 0.78
- reading: program

## Description

A laser scanning lens by Minolta Camera Kabushiki Kaisha from the patent "F.theta lens system with
variable focal length". It has 4 elements with spherical surfaces only. The focal length is 100 to
50 mm at f/50, with a half field of 29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.78 um.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 100 | 50 | 29 | 1.19 | 135.292 |
| 2 | 70 | 50 | not given | 3.58 | 103.375 |
| 3 | 50 | 50 | not given | 7.05 | 79.9728 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.799 | 1.43 | 1.73 | element 1 |
| 2 | -22.502 | 0.24 | air |  |
| 3 | -31.291 | 1.67 | 1.71045 | element 2 |
| 4 | -92.356 | d4 | air |  |
| 5 | -61.249 | 3.57 | 1.48457 | element 3 |
| 6 | -16.186 | 2.14 | air |  |
| 7 | -3661.9 | 4.31 | 1.61 | element 4 |
| 8 | -34.174 | d8 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table 5 |
| f_2 | focal length | position 2 | 70 | mm | 0.4 | printed | table 5 |
| f_3 | focal length | position 3 | 50 | mm | 0.4 | printed | table 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 71.4003), `f_3`
  (calculated 50.4716). The printed focal lengths of the shorter positions seem to be round numbers.
- The stop is the turning mirror in front of the lens; its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.