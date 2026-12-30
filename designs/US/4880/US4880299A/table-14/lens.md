# Laser scanning lens, 6 elements, 50 mm, f/3

- lens: US4880299A/table-14
- source: US4880299A
- example: Table 14, in text.md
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
| 1 | infinity | 13.604 | air | stop |
| 2 | -30.055 | 2.502 | 1.51508 | element 1 |
| 3 | 56.761 | 11.509 | air |  |
| 4 | 243.775 | 5.924 | 1.51508 | element 2 |
| 5 | -37.99 | 10.049 | air |  |
| 6 | 72.876 | 7.555 | 1.51508 | element 3 |
| 7 | -103.442 | 22.709 | air |  |
| 8 | 50.111 | 12 | 1.80094 | element 4 |
| 9 | -191.063 | 4.763 | air |  |
| 10 | -76.937 | 13.683 | 1.80094 | element 5 |
| 11 | 29.161 | 7.487 | air |  |
| 12 | 75.759 | 3 | 1.80094 | element 6 |
| 13 | -118.897 | 21.652708 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Table 14 in text.md |
| bf | paraxial focus from the last surface of the table |  | 21.652 | mm | 0.0866 | printed | lens table of Table 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
