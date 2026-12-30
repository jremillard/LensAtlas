# Laser scanning lens, 6 elements, 50 mm, f/3

- lens: US4880299A/table-16
- source: US4880299A
- example: Table 16, in text.md
- type: laser scanning lens
- elements: 6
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
system for laser COM". It has 6 elements with spherical surfaces only. The focal length is 50 mm at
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
| 1 | infinity | 16.408 | air | stop |
| 2 | -33.031 | 2.502 | 1.51508 | element 1 |
| 3 | 56.07 | 11.187 | air |  |
| 4 | 209.177 | 5.251 | 1.74969 | element 2 |
| 5 | -50.166 | 13.606 | air |  |
| 6 | 66.646 | 15.412 | 1.61052 | element 3 |
| 7 | -187.673 | 26.245 | air |  |
| 8 | 55.42 | 8.189 | 1.80094 | element 4 |
| 9 | -228.445 | 5.372 | air |  |
| 10 | -57.786 | 2.427 | 1.74969 | element 5 |
| 11 | 34.122 | 4.298 | air |  |
| 12 | 90.415 | 1.6 | 1.80094 | element 6 |
| 13 | -117.172 | 20.394166 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Table 16 in text.md |
| bf | paraxial focus from the last surface of the table |  | 20.395 | mm | 0.0816 | printed | lens table of Table 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
