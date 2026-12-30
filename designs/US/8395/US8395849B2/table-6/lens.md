# Camera lens, 9 elements, 40 mm, f/2.86

- lens: US8395849B2/table-6
- source: US8395849B2
- example: Table 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 40
- f_number: 2.86
- half_field_deg: 20.62
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped with
imaging lens and method for manufacturing imaging lens". It has 9 elements with spherical surfaces
only. The focal length is 40 mm at f/2.86, with a half field of 20.62 degrees. The table gives it
focused at infinity and at 2 near distances, to a magnification of -1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.62 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d3 | d13 |
|---|---|---|---|
| 1 | infinity | 12.5 | 1.2 |
| 2 | 78.806 | 12.3875 | 16.3191 |
| 3 | 38.449 | 12.5 | 31.2385 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.4826 | 1.85 | 1.744 / 44.79 | element 1 |
| 2 | 13.5172 | 3.35 | 1.78472 / 25.68 | element 2 |
| 3 | 13.7673 | d3 | air |  |
| 4 | 37.3029 | 6.1 | 1.7725 / 49.6 | element 3 |
| 5 | -17.7447 | 1.5 | 1.54814 / 45.78 | element 4 |
| 6 | 2349.4438 | 2.5 | air |  |
| 7 | infinity | 7.2 | air | stop |
| 8 | -24.6368 | 1.4 | 1.74077 / 27.79 | element 5 |
| 9 | 49.4961 | 1.7 | air |  |
| 10 | -44.0723 | 3.3 | 1.6516 / 58.55 | element 6 |
| 11 | -21.6733 | 0.24 | air |  |
| 12 | 56.9313 | 3.9 | 1.741 / 52.64 | element 7 |
| 13 | -36.289 | d13 | air |  |
| 14 | -331.4266 | 1.6 | 1.7725 / 49.6 | element 8 |
| 15 | 39.0571 | 1 | air |  |
| 16 | 57.2603 | 3.6 | 1.54814 / 45.78 | element 9 |
| 17 | -58.836 | 39.816906 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40 | mm | 0.16 | printed | lens table of Table 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.82 | mm | 0.159 | printed | lens table of Table 6 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Table 6 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 3, 13 of the patent change with the object distance. The table gives all
  printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
