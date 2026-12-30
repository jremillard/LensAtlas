# Laser scanning lens, 7 elements, 50 mm, f/3

- lens: US4880299A/table-7
- source: US4880299A
- example: Table 7, in text.md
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
| 1 | infinity | 20.42 | air | stop |
| 2 | -29.253 | 2.5 | 1.51508 | element 1 |
| 3 | 81.494 | 5.82 | air |  |
| 4 | -56.324 | 7.408 | 1.51508 | element 2 |
| 5 | -39.509 | 0.012 | air |  |
| 6 | 115.612 | 5.414 | 1.51508 | element 3 |
| 7 | -54.138 | 9.995 | air |  |
| 8 | 57.246 | 6.927 | 1.61052 | element 4 |
| 9 | -292.997 | 16.896 | air |  |
| 10 | 67.687 | 6.637 | 1.74969 | element 5 |
| 11 | -350.764 | 3.153 | air |  |
| 12 | -74.159 | 2.387 | 1.51508 | element 6 |
| 13 | 28.396 | 4.811 | air |  |
| 14 | 229.052 | 2.58 | 1.74969 | element 7 |
| 15 | -103.592 | 31.563631 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Table 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 31.563 | mm | 0.126 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
