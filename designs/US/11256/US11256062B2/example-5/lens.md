# Telephoto lens, 17 elements, 103 mm, f/2.92

- lens: US11256062B2/example-5
- source: US11256062B2
- example: Example 5, in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: constant index
- configurations: 3
- object: finite
- focal_length_mm: 103
- f_number: 2.92
- half_field_deg: 11.86
- wavelength_um: 0.4358
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 17 elements with spherical surfaces only. The focal length is 103 mm at f/2.92,
with a half field of 11.86 degrees. The table gives it focused at infinity and at 2 near distances,
to a magnification of -1.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.86 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d11 | d17 | d18 | d24 |
|---|---|---|---|---|---|
| 1 | infinity | 2.22 | 26.02 | 31.12 | 2.79 |
| 2 | 218.56 | 10.05 | 18.18 | 20.01 | 13.91 |
| 3 | 112.35 | 25.86 | 2.38 | 1.5 | 32.42 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.65 | air |  |
| 2 | 280.506 | 3.86 | 1.90366 / 31.3 | element 1 |
| 3 | -155.521 | 0.18 | air |  |
| 4 | 90.445 | 4.98 | 1.618 / 63.4 | element 2 |
| 5 | -428.051 | 0.72 | air |  |
| 6 | -168.375 | 1.76 | 1.85478 / 24.8 | element 3 |
| 7 | 49.135 | 0.16 | air |  |
| 8 | 50.643 | 4.33 | 1.59282 / 68.6 | element 4 |
| 9 | -3862.73 | 0.16 | air |  |
| 10 | 47.252 | 3.14 | 1.76385 / 48.5 | element 5 |
| 11 | 168.899 | d11 | air |  |
| 12 | -3318.61 | 1.1 | 1.713 / 53.9 | element 6 |
| 13 | 37.46 | 2.85 | air |  |
| 14 | 2814.658 | 1 | 1.54814 / 45.8 | element 7 |
| 15 | 35.083 | 0.5 | air |  |
| 16 | 36.82 | 2.77 | 1.94595 / 18 | element 8 |
| 17 | 71.909 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 118.625 | 3.76 | 1.76385 / 48.5 | element 9 |
| 20 | -72.671 | 0.2 | air |  |
| 21 | 94.57 | 4.31 | 1.497 / 81.5 | element 10 |
| 22 | -55.657 | 0.02 | air |  |
| 23 | -55.917 | 1.1 | 1.85478 / 24.8 | element 11 |
| 24 | -202.945 | d24 | air |  |
| 25 | 293.527 | 2.05 | 1.80809 / 22.8 | element 12 |
| 26 | -142.811 | 1.33 | 1.83481 / 42.7 | element 13 |
| 27 | 41.657 | 6.12 | air |  |
| 28 | 40.751 | 10.6 | 1.53172 / 48.8 | element 14 |
| 29 | -58.201 | 1.7 | 1.90366 / 31.3 | element 15 |
| 30 | -339.901 | 9.7 | air |  |
| 31 | -186.072 | 1.91 | 1.80518 / 25.4 | element 16 |
| 32 | -86.876 | 17.95 | air |  |
| 33 | -54.071 | 1.81 | 1.883 / 40.8 | element 17 |
| 34 | 389.203 | 15.14 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.14 | mm | 0.0606 | printed | lens table of Example 5 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.005 | printed | lens table of Example 5 in text.md |
| magnification_3 | magnification | position 3 | -1.5 |  | 0.015 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 11, 17, 18, 24 of the patent change with the object distance. The table
  gives all printed settings.
- The object distance of the near settings is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
- The patent also prints spaces for "β = -1.0" and "β = -2.0". With them and the image at the
  printed 15.14 mm, the magnification comes out as -0.50 and about -1.5, so they are not filed.
