# Laser scanning lens, 6 elements, 100 to 70 mm, f/50

- lens: US4917483A/table-10
- source: US4917483A
- example: Table 10, in text.md
- type: laser scanning lens
- elements: 6
- surfaces: sphere
- materials: constant index
- configurations: 2
- object: infinity
- focal_length_mm: 100 to 70
- f_number: 50
- half_field_deg: 29
- wavelength_um: 0.78
- reading: program

## Description

A laser scanning lens by Minolta Camera Kabushiki Kaisha from the patent "F.theta lens system with
variable focal length". It has 6 elements with spherical surfaces only. The focal length is 100 to
70 mm at f/50, with a half field of 29 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.78 um.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d1 |
|---|---|---|---|---|---|---|
| 1 | 100 | 50 | 29 | 3.5 | 141.150887 | 10 |
| 2 | 70 | 50 | not given | 17.92 | 111.978786 | 24.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop |
| 2 | -65.331 | 4.71 | 1.6 | element 1 |
| 3 | -31.88 | 4 | air |  |
| 4 | -18.857 | 3.8 | 1.67 | element 2 |
| 5 | -88.425 | d5 | air |  |
| 6 | -94.426 | 16.47 | 1.65 | element 3 |
| 7 | -49.334 | 0.5 | air |  |
| 8 | -173.86 | 17 | 1.6 | element 4 |
| 9 | -78.584 | 0.29 | air |  |
| 10 | -2461.05 | 14.5 | 1.6 | element 5 |
| 11 | -143.2 | 0.5 | air |  |
| 12 | 671 | 15 | 1.6 | element 6 |
| 13 | -274.69 | d13 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Table 10 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The sum of the stop distance, the lens and the image distance is the same in both positions, so
  the printed distances are right.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
