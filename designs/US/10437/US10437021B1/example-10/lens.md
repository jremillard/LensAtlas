# Camera lens, 9 elements, 18.6 mm, f/1.8

- lens: US10437021B1/example-10
- source: US10437021B1
- example: Example 10, in text.md
- type: camera lens
- elements: 9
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

A camera lens from the patent "High performance lenses". It has 9 elements with spherical surfaces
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
| 1 | -74.74 | 1 | 1.64 / 60.21 | element 1 |
| 2 | 17.58 | 7.31 | air |  |
| 3 | -15.23 | 7.5 | 1.76 / 52.33 | element 2 |
| 4 | -20.29 | 0.39 | air |  |
| 5 | 40.45 | 4.2 | 2 / 25.44 | element 3 |
| 6 | -170.45 | 19.13 | air |  |
| 7 | infinity | 0 | air | stop in the patent, stop |
| 8 | 52.39 | 3.5 | 1.68 / 55.56 | 7 in the patent, element 4 |
| 9 | -23.2 | 0.75 | 1.85 / 23.79 | 8 in the patent, element 5 |
| 10 | 16.38 | 4.2 | 1.62 / 63.41 | 9 in the patent, element 6 |
| 11 | -44.93 | 0.1 | air | 10 in the patent |
| 12 | 17.56 | 6 | 1.8 / 46.57 | 11 in the patent, element 7 |
| 13 | 17.05 | 11.53 | air | 12 in the patent |
| 14 | 35.36 | 5.25 | 1.92 / 20.88 | 13 in the patent, element 8 |
| 15 | -18.2 | 2.4 | 1.95 / 32.32 | 14 in the patent, element 9 |
| 16 | infinity | 2 | air | 15 in the patent |
| 17 | infinity | 0.5 | 1.52 / 64.2 | 16 in the patent |
| 18 | infinity | 8.17 | air | 17 in the patent |
| 19 | infinity | 0.7 | 1.52 / 64.2 | 18 in the patent |
| 20 | infinity | 0.4 | air | 19 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.6 | mm | 0.0744 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the indices with two decimals only. The image therefore lies up to 0.26 mm away
  from the printed plane.
