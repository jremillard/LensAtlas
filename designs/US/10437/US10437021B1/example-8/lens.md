# Camera lens, 10 elements, 18.6 mm, f/1.8

- lens: US10437021B1/example-8
- source: US10437021B1
- example: Example 8, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.6
- f_number: 1.8
- half_field_deg: 25.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "High performance lenses". It has 10 elements with spherical surfaces
only. The focal length is 18.6 mm at f/1.8, with a half field of 25.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -64.53 | 0.75 | 1.57 / 56.06 | element 1 |
| 2 | 16.82 | 8.43 | air |  |
| 3 | -17.03 | 7.42 | 1.88 / 40.81 | element 2 |
| 4 | -22.5 | 0.1 | air |  |
| 5 | 39.73 | 3.19 | 2 / 25.44 | element 3 |
| 6 | -169.81 | 14.72 | air |  |
| 7 | infinity | 0 | air | stop in the patent, stop |
| 8 | 70.55 | 2.93 | 1.57 / 56.06 | 7 in the patent, element 4 |
| 9 | -33.6 | 0.49 | 1.85 / 23.79 | 8 in the patent, element 5 |
| 10 | 18.6 | 4.45 | 1.5 / 81.59 | 9 in the patent, element 6 |
| 11 | -30.36 | 0.15 | air | 10 in the patent |
| 12 | 23.8 | 5.03 | 1.74 / 49.24 | 11 in the patent, element 7 |
| 13 | 33.02 | 18.76 | air | 12 in the patent |
| 14 | 41.1 | 2.73 | 2 / 25.44 | 13 in the patent, element 8 |
| 15 | -118.59 | 0.1 | air | 14 in the patent |
| 16 | 23.28 | 4.62 | 1.5 / 81.59 | 15 in the patent, element 9 |
| 17 | -62.49 | 0.72 | 1.73 / 54.67 | 16 in the patent, element 10 |
| 18 | 21.53 | 2 | air | 17 in the patent |
| 19 | infinity | 0.5 | 1.52 / 64.2 | 18 in the patent |
| 20 | infinity | 6.91 | air | 19 in the patent |
| 21 | infinity | 0.7 | 1.52 / 64.2 | 20 in the patent |
| 22 | infinity | 0.4 | air | 21 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.6 | mm | 0.0744 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the indices with two decimals only. The image therefore lies up to 0.26 mm away
  from the printed plane.
