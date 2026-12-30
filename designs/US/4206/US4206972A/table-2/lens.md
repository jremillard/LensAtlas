# Camera lens, 10 elements, 1 mm, f/4

- lens: US4206972A/table-2
- source: US4206972A
- example: Table 2, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 20.5
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens from the patent "High resolving objective covering a wide spectral r nge". It has 10
elements with spherical surfaces only. The focal length is 1 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: 0.091 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5771 | 0.0624 | 1.53187 / 51.54 | element 1 |
| 2 | 1.1395 | 0.0096 | air |  |
| 3 | 0.3863 | 0.0889 | 1.59424 / 57.97 | element 2 |
| 4 | 4.0873 | 0.0298 | 1.53187 / 51.54 | element 3 |
| 5 | 0.2594 | 0.182 | air |  |
| 6 | 1.8215 | 0.072 | 1.56606 / 60.48 | element 4 |
| 7 | -0.1794 | 0.024 | 1.56028 / 53.67 | element 5 |
| 8 | 0.3579 | 0.0626 | 1.56606 / 60.48 | element 6 |
| 9 | -38.0006 | 0.064 | air |  |
| 10 | -0.3624 | 0.04 | 1.65968 / 33.15 | element 7 |
| 11 | -5.2876 | 0.104 | 1.59424 / 57.97 | element 8 |
| 12 | -0.4172 | 0.096 | air |  |
| 13 | 1.6014 | 0.112 | 1.59424 / 57.97 | element 9 |
| 14 | -0.8313 | 0.4871 | air |  |
| 15 | -0.5332 | 0.0464 | 1.51859 / 63.87 | element 10 |
| 16 | -5.7546 | 0.032 | air |  |
| 17 | infinity | 0.08 | 1.51859 |  |
| 18 | infinity | 0.000298 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The aperture lies behind the first cemented meniscus lens and in front of the triple lens (text).
  The place within this space is not printed, the middle is used.
