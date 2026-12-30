# Laser scanning lens, 7 elements, 50 mm, f/3

- lens: US4880299A/table-8
- source: US4880299A
- example: Table 8, in text.md
- type: laser scanning lens
- elements: 7
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 3
- half_field_deg: 10
- wavelength_um: 0.6328
- reading: program

## Description

A laser scanning lens by Minolta Camera Kabushiki Kaisha from the patent "Telecentric f.theta. lens
system for laser COM". It has 7 elements with spherical surfaces only. The focal length is 50 mm at
f/3, with a half field of 10 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.6328 um.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 18.387 | air | stop |
| 2 | -28.368 | 2.489 | 1.51508 | element 1 |
| 3 | 71.718 | 6.889 | air |  |
| 4 | -53.394 | 9.714 | 1.51508 | element 2 |
| 5 | -39.242 | 0.012 | air |  |
| 6 | 141.442 | 6.156 | 1.51508 | element 3 |
| 7 | -52.965 | 10.082 | air |  |
| 8 | 53.299 | 6.927 | 1.74969 | element 4 |
| 9 | -386.46 | 18.525 | air |  |
| 10 | 57.416 | 6.637 | 1.51508 | element 5 |
| 11 | -224.512 | 1.5 | air |  |
| 12 | -67.889 | 2.387 | 1.80094 | element 6 |
| 13 | 34.006 | 6.638 | air |  |
| 14 | 200.683 | 2.8 | 1.74969 | element 7 |
| 15 | -61.727 | 30.163788 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Table 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 30.167 | mm | 0.121 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
