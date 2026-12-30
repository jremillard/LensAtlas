# Laser scanning lens, 4 elements, 100 to 70 mm

- lens: US4917483A/embodiment-8
- source: US4917483A
- example: Embodiment 8, in text.md
- type: laser scanning lens
- elements: 4
- surfaces: sphere
- materials: constant index
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 70
- f_number: not given
- half_field_deg: 40
- wavelength_um: 0.78
- reading: program

## Description

A laser scanning lens by Minolta Camera Kabushiki Kaisha from the patent "F.theta lens system with
variable focal length". It has 4 elements with spherical surfaces only. The focal length is 100 to
70 mm, with a half field of 40 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 100 | not given | 40 | 2.36 | 134.630725 |
| 2 | 70 | not given | not given | 6.59 | 104.413007 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.775 | 1.89 | 1.6 | element 1 |
| 2 | -26.099 | 1.89 | air |  |
| 3 | -14.301 | 1.89 | 1.73 | element 2 |
| 4 | -64.328 | d4 | air |  |
| 5 | -60.977 | 7.08 | 1.6 | element 3 |
| 6 | -21.443 | 0.47 | air |  |
| 7 | -1177.4 | 6.6 | 1.6 | element 4 |
| 8 | -48.367 | d8 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 70.7251). The
  patent means something else, or the number was misread.
