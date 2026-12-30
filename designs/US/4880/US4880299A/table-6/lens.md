# Laser scanning lens, 7 elements, 50 mm, f/3

- lens: US4880299A/table-6
- source: US4880299A
- example: Table 6, in text.md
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
| 1 | infinity | 18.461 | air | stop |
| 2 | -29.916 | 2.5 | 1.51508 | element 1 |
| 3 | 80.521 | 8.849 | air |  |
| 4 | -48.446 | 4.519 | 1.51508 | element 2 |
| 5 | -38.78 | 0.299 | air |  |
| 6 | 216.418 | 5.414 | 1.74969 | element 3 |
| 7 | -62.043 | 12.63 | air |  |
| 8 | 70.049 | 6.927 | 1.74969 | element 4 |
| 9 | -462.55 | 18.377 | air |  |
| 10 | 65.961 | 6.637 | 1.74969 | element 5 |
| 11 | -264.21 | 4.405 | air |  |
| 12 | -93.256 | 2.387 | 1.74969 | element 6 |
| 13 | 32.887 | 5.313 | air |  |
| 14 | 179.107 | 2.58 | 1.74969 | element 7 |
| 15 | -76.677 | 28.312859 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Table 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 28.312 | mm | 0.113 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
