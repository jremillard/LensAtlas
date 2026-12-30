# Laser scanning lens, 6 elements, 100 to 70 mm, f/50

- lens: US4917483A/table-4
- source: US4917483A
- example: Table 4, in text.md
- type: laser scanning lens
- elements: 6
- surfaces: sphere
- materials: constant index
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 70
- f_number: 50
- half_field_deg: 50
- wavelength_um: 0.78
- reading: program

## Description

A laser scanning lens by Minolta Camera Kabushiki Kaisha from the patent "F.theta lens system with
variable focal length". It has 6 elements with spherical surfaces only. The focal length is 100 to
70 mm at f/50, with a half field of 50 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 |
|---|---|---|---|---|---|
| 1 | 100 | 50 | 50 | 2.35 | 147.646057 |
| 2 | 70 | 50 | not given | 9.35 | 115.493401 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.962 | 2.94 | 1.57 | element 1 |
| 2 | -19.245 | 1.06 | air |  |
| 3 | -19.23 | 2.35 | 1.73 | element 2 |
| 4 | -28.526 | 3.12 | air |  |
| 5 | -18.629 | 2.35 | 1.73 | element 3 |
| 6 | -62.423 | d6 | air |  |
| 7 | -73.618 | 12.94 | 1.57 | element 4 |
| 8 | -27.369 | 0.59 | air |  |
| 9 | -141.81 | 6.47 | 1.6 | element 5 |
| 10 | -67.946 | 0.29 | air |  |
| 11 | -554.89 | 10 | 1.6 | element 6 |
| 12 | -97.198 | d12 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror in front of the lens; its distance is not printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 70.5973). The
  patent means something else, or the number was misread.
