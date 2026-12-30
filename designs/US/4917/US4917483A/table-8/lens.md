# Laser scanning lens, 5 elements, 100 to 70 mm, f/50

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
- f_number: 50
- half_field_deg: 29
- wavelength_um: 0.78
- reading: program

## Description

A laser scanning lens by Minolta Camera Kabushiki Kaisha from the patent "F.theta lens system with
variable focal length". It has 5 elements with spherical surfaces only. The focal length is 100 to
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d1 |
|---|---|---|---|---|---|---|
| 1 | 100 | 50 | 29 | 3.53 | 133.602022 | 20 |
| 2 | 70 | 50 | not given | 37.77 | 114.189109 | 5.18 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop |
| 2 | -40.603 | 4.71 | 1.6 | element 1 |
| 3 | -55.421 | 2.35 | air |  |
| 4 | -46.421 | 2.35 | 1.6 | element 2 |
| 5 | -80.026 | d5 | air |  |
| 6 | -79.012 | 20 | 1.65 | element 3 |
| 7 | -58.09 | 0.59 | air |  |
| 8 | -537.28 | 22 | 1.63 | element 4 |
| 9 | -111.38 | 0.29 | air |  |
| 10 | 219.88 | 13.53 | 1.6 | element 5 |
| 11 | -256.74 | d11 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Table 8 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The sum of the stop distance, the lens and the image distance is the same in both positions, so
  the printed distances are right.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
