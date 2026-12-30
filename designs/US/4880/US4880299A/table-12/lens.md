# Laser scanning lens, 7 elements, 50 mm, f/3

- lens: US4880299A/table-12
- source: US4880299A
- example: Table 12, in text.md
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
| 1 | infinity | 20.176 | air | stop |
| 2 | -40.25 | 2.498 | 1.51508 | element 1 |
| 3 | 53.272 | 10.296 | air |  |
| 4 | 123.449 | 5.153 | 1.74969 | element 2 |
| 5 | -72.065 | 15.676 | air |  |
| 6 | 69.492 | 11.147 | 1.74969 | element 3 |
| 7 | -398.267 | 21.18 | air |  |
| 8 | 129.717 | 5.45 | 1.74969 | element 4 |
| 9 | -227.55 | 2.402 | air |  |
| 10 | 56.615 | 8.334 | 1.74969 | element 5 |
| 11 | -2234.934 | 2.3 | air |  |
| 12 | -62.389 | 2.913 | 1.74969 | element 6 |
| 13 | 32.672 | 4.948 | air |  |
| 14 | 65.931 | 3.657 | 1.74969 | element 7 |
| 15 | 667.179 | 19.951573 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Table 12 in text.md |
| bf | paraxial focus from the last surface of the table |  | 19.952 | mm | 0.0798 | printed | lens table of Table 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
