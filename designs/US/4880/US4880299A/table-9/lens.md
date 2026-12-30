# Laser scanning lens, 7 elements, 50 mm, f/3

- lens: US4880299A/table-9
- source: US4880299A
- example: Table 9, in text.md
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
| 1 | infinity | 22.258 | air | stop |
| 2 | -27.716 | 2.444 | 1.51508 | element 1 |
| 3 | 103.345 | 9 | air |  |
| 4 | -65.055 | 4.222 | 1.51508 | element 2 |
| 5 | -43.803 | 0.333 | air |  |
| 6 | 310.922 | 5.556 | 1.74969 | element 3 |
| 7 | -56.436 | 12.556 | air |  |
| 8 | 63.645 | 6.889 | 1.74969 | element 4 |
| 9 | -805.257 | 16.289 | air |  |
| 10 | 87.374 | 6.667 | 1.74969 | element 5 |
| 11 | infinity | 6.489 | air |  |
| 12 | -100.649 | 2.333 | 1.74969 | element 6 |
| 13 | 33.706 | 2.556 | air |  |
| 14 | 104.231 | 3.556 | 1.74969 | element 7 |
| 15 | -79.194 | 26.909801 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Table 9 in text.md |
| bf | paraxial focus from the last surface of the table |  | 26.909 | mm | 0.108 | printed | lens table of Table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
