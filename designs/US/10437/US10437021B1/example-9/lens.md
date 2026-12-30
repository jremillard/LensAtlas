# Camera lens, 10 elements, 18.6 mm, f/1.8

- lens: US10437021B1/example-9
- source: US10437021B1
- example: Example 9, in text.md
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -92.68 | 0.54 | 1.49 / 70.44 | element 1 |
| 2 | 14.47 | 5.04 | air |  |
| 3 | -18.82 | 6.33 | 1.88 / 40.81 | element 2 |
| 4 | -23.76 | 0.08 | air |  |
| 5 | 31.87 | 2.82 | 2 / 25.46 | element 3 |
| 6 | 2421.59 | 0.79 | air |  |
| 7 | 20.99 | 5.7 | 1.95 / 17.98 | element 4 |
| 8 | 12.97 | 8.03 | air |  |
| 9 | infinity | 0.09 | air | stop |
| 10 | 24.26 | 4.37 | 1.7 / 55.46 | element 5 |
| 11 | -14 | 0.55 | 1.85 / 23.78 | element 6 |
| 12 | 31.37 | 4.78 | air |  |
| 13 | 35.34 | 4.53 | 1.5 / 81.56 | element 7 |
| 14 | -27.65 | 0.02 | air |  |
| 15 | -68.42 | 2.49 | 2.1 / 17.02 | element 8 |
| 16 | -26.46 | 0.06 | air |  |
| 17 | 40.74 | 5.54 | 1.55 / 75.5 | element 9 |
| 18 | -15.17 | 0.57 | 1.81 / 40.73 | element 10 |
| 19 | 195.65 | 20.93 | air |  |
| 20 | infinity | 1.37 | 1.52 / 64.21 |  |
| 21 | infinity | 0.46 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.6 | mm | 0.0744 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the indices with two decimals only. The image therefore lies up to 0.26 mm away
  from the printed plane.
