# Laser scanning lens, 9 elements, 50 mm, f/3

- lens: US4880299A/table-1
- source: US4880299A
- example: Table 1, in text.md
- type: laser scanning lens
- elements: 9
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
system for laser COM". It has 9 elements with spherical surfaces only. The focal length is 50 mm at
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
| 1 | infinity | 21.461 | air | stop |
| 2 | -108.861 | 3 | 1.51508 | element 1 |
| 3 | -68.207 | 2.5 | air |  |
| 4 | -28.749 | 2.5 | 1.51508 | element 2 |
| 5 | 81.065 | 9.8 | air |  |
| 6 | -121.077 | 3.8 | 1.51508 | element 3 |
| 7 | -51.016 | 1 | air |  |
| 8 | 233.872 | 5.5 | 1.74969 | element 4 |
| 9 | -75.441 | 11.8 | air |  |
| 10 | 73.191 | 5.5 | 1.74969 | element 5 |
| 11 | -406.367 | 10.4 | air |  |
| 12 | 217.151 | 4 | 1.74969 | element 6 |
| 13 | -238.979 | 1.8 | air |  |
| 14 | 68.249 | 3.6 | 1.74969 | element 7 |
| 15 | -553.879 | 4.2 | air |  |
| 16 | -94.861 | 2.8 | 1.74969 | element 8 |
| 17 | 29.74 | 4.2 | air |  |
| 18 | 323.347 | 4.2 | 1.74969 | element 9 |
| 19 | -140.24 | 27.536772 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 27.538 | mm | 0.11 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
