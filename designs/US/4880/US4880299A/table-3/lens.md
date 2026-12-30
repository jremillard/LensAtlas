# Laser scanning lens, 8 elements, 50 mm, f/3

- lens: US4880299A/table-3
- source: US4880299A
- example: Table 3, in text.md
- type: laser scanning lens
- elements: 8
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
system for laser COM". It has 8 elements with spherical surfaces only. The focal length is 50 mm at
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
| 1 | infinity | 22.713 | air | stop |
| 2 | -31.047 | 2.494 | 1.51508 | element 1 |
| 3 | 76.304 | 8.579 | air |  |
| 4 | -51.692 | 3.739 | 1.51508 | element 2 |
| 5 | -38.767 | 0.843 | air |  |
| 6 | 196.465 | 5.372 | 1.74969 | element 3 |
| 7 | -72.87 | 11.684 | air |  |
| 8 | 67.826 | 7.319 | 1.51508 | element 4 |
| 9 | -256.797 | 14.054 | air |  |
| 10 | 112.614 | 5.486 | 1.74969 | element 5 |
| 11 | -235.723 | 6.599 | air |  |
| 12 | 63.72 | 4.772 | 1.80094 | element 6 |
| 13 | -450.816 | 2.825 | air |  |
| 14 | -88.744 | 3.522 | 1.80094 | element 7 |
| 15 | 31.661 | 2.989 | air |  |
| 16 | 2140.319 | 3.52 | 1.80094 | element 8 |
| 17 | -96.036 | 27.341764 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 27.343 | mm | 0.109 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
