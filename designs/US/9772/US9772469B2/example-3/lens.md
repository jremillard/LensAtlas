# Telephoto lens, 7 elements, 75 mm, f/2.85

- lens: US9772469B2/example-3
- source: US9772469B2
- example: Example 3, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 75
- f_number: 2.85
- half_field_deg: 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Ricoh Company, Ltd. from the patent "Image forming lens and image capturing
device". It has 7 elements with spherical surfaces only. The focal length is 75 mm at f/2.85, with a
half field of 6.1 degrees. The table gives it focused at infinity and at 2 near distances, to a
magnification of -0.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.1 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d7 |
|---|---|---|
| 1 | infinity | 5.5396 |
| 2 | 549.88 | 10.56583 |
| 3 | 299.83 | 15.59206 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.839 | 3.82 | 1.618 / 63.33 | element 1 |
| 2 | 272.474 | 11.49 | air |  |
| 3 | 27.476 | 5.44 | 1.497 / 81.54 | element 2 |
| 4 | -70.667 | 3.09 | 1.60342 / 38.03 | element 3 |
| 5 | 18.755 | 0.88 | air |  |
| 6 | 26.305 | 3.06 | 1.788 / 47.37 | element 4 |
| 7 | 77.619 | d7 | air |  |
| 8 | infinity | 2 | air | stop |
| 9 | -56.871 | 6.95 | 1.84666 / 23.78 | element 5 |
| 10 | -18.512 | 2.13 | 1.62004 / 36.26 | element 6 |
| 11 | 17.14 | 10.5 | air |  |
| 12 | 26.847 | 3.41 | 1.6779 / 55.34 | element 7 |
| 13 | -414.636 | 20.19 | air |  |
| 14 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 15 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 75 | mm | 0.3 | printed | lens table of Example 3 in text.md |
| magnification_2 | magnification | position 2 | -0.15 |  | 0.0015 | printed | lens table of Example 3 in text.md |
| magnification_3 | magnification | position 3 | -0.3 |  | 0.003 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 7 of the patent changes with the object distance. The table gives all
  printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
