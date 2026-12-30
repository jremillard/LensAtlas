# Laser scanning lens, 6 elements, 50 mm, f/3

- lens: US4880299A/table-13
- source: US4880299A
- example: Table 13, in text.md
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
| 1 | infinity | 15.269 | air | stop |
| 2 | -33.434 | 2.502 | 1.51508 | element 1 |
| 3 | 54.783 | 11.645 | air |  |
| 4 | 315.383 | 5.024 | 1.74969 | element 2 |
| 5 | -52.63 | 13.575 | air |  |
| 6 | 71.581 | 5.957 | 1.74969 | element 3 |
| 7 | -193.478 | 22.548 | air |  |
| 8 | 61.869 | 4.769 | 1.74969 | element 4 |
| 9 | -237.209 | 6.5 | air |  |
| 10 | -68.707 | 1.615 | 1.74969 | element 5 |
| 11 | 33.684 | 4.623 | air |  |
| 12 | 104.76 | 3.623 | 1.74969 | element 6 |
| 13 | -81.195 | 28.623176 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Table 13 in text.md |
| bf | paraxial focus from the last surface of the table |  | 28.545 | mm | 0.114 | printed | lens table of Table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces add up to 97.65 mm and the patent prints a sum of 97.950 mm. With 4.923 instead of
  4.623 for the space after surface 11 the sum, the focal length (49.997 mm) and the image distance
  (28.542 mm) all agree with the print. So 4.623 is most likely a misprint. It is kept as printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
