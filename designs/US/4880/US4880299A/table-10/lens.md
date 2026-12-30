# Laser scanning lens, 7 elements, 50 mm, f/3

- lens: US4880299A/table-10
- source: US4880299A
- example: Table 10, in text.md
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
| 1 | infinity | 23.057 | air | stop |
| 2 | -26.862 | 2.444 | 1.51508 | element 1 |
| 3 | 102.079 | 9 | air |  |
| 4 | -117.212 | 5.543 | 1.51508 | element 2 |
| 5 | -51.567 | 0.401 | air |  |
| 6 | 375.326 | 5.73 | 1.74969 | element 3 |
| 7 | -51.644 | 11.423 | air |  |
| 8 | 62.379 | 7.274 | 1.74969 | element 4 |
| 9 | 195.408 | 17.876 | air |  |
| 10 | 63.504 | 6.667 | 1.74969 | element 5 |
| 11 | 209.685 | 7.301 | air |  |
| 12 | infinity | 3.5 | 1.74969 | element 6 |
| 13 | 28.934 | 2 | air |  |
| 14 | 57.507 | 3.556 | 1.74969 | element 7 |
| 15 | -261.844 | 24.887206 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Table 10 in text.md |
| bf | paraxial focus from the last surface of the table |  | 24.888 | mm | 0.0996 | printed | lens table of Table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
