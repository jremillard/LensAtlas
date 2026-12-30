# Camera lens, 9 elements, 86 mm, f/1.45

- lens: US7924511B2/example-4
- source: US7924511B2
- example: Example 4, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 86
- f_number: 1.45
- half_field_deg: 14.2
- magnification: -0.1145
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, method for focusing, and imaging
apparatus equipped therewith". It has 9 elements with spherical surfaces only. The focal length is
86 mm at f/1.45, with a half field of 14.2 degrees. The table gives it focused at infinity and at
one near distance, to a magnification of -0.11.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d7 | d18 |
|---|---|---|---|
| 1 | infinity | 15.10219 | 38.068241 |
| 2 | 731.5216 | 4.28681 | 48.878241 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.1005 | 11.2 | 1.603 / 65.47 | element 1 |
| 2 | 389.6297 | 0.1 | air |  |
| 3 | 43.205 | 7.6 | 1.804 / 46.58 | element 2 |
| 4 | 64.2685 | 4.23 | air |  |
| 5 | 193.6555 | 2.3 | 1.6727 / 32.11 | element 3 |
| 6 | 28.1335 | 10.7 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 51.1641 | 3.6 | 1.7725 / 49.61 | element 4 |
| 9 | -1655.5923 | 3.3 | air |  |
| 10 | -46.105 | 1.5 | 1.58144 / 40.75 | element 5 |
| 11 | 49.806 | 6 | air |  |
| 12 | -44.6366 | 1.4 | 1.58144 / 40.75 | element 6 |
| 13 | 62.8163 | 7.3 | 1.7725 / 49.61 | element 7 |
| 14 | -38.9308 | 0.1 | air |  |
| 15 | 93.9046 | 3.4 | 1.6968 / 55.52 | element 8 |
| 16 | -187.3176 | 2.29 | air |  |
| 17 | -57.0412 | 2 | 1.7725 / 49.61 | element 9 |
| 18 | -59.6536 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 86 | mm | 0.344 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.08 | mm | 0.152 | printed | lens table of Example 4 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 48.8782 | mm | 0.2 | printed | lens table of Example 4 in text.md |
| magnification_2 | magnification | position 2 | -0.11454 |  | 0.0011 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 7 of the patent changes with the object distance. The table gives all
  printed settings.
