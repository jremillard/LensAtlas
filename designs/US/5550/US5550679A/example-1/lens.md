# Zoom projection lens, 9 elements, 104.92 mm, f/3.6

- lens: US5550679A/example-1
- source: US5550679A
- example: Example 1, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 104.92
- f_number: 3.6
- half_field_deg: 28.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Projection lens apparatus having a
plurality of lens groups to perform zooming". It has 9 elements with spherical surfaces only. The
focal length is 104.92 mm at f/3.6, with a half field of 28.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 202.99 | 3.6 | 1.51633 / 64.2 | element 1 |
| 2 | 57.14 | 11.45 | air |  |
| 3 | 734.76 | 3.2 | 1.62299 / 58.2 | element 2 |
| 4 | 69.13 | 17.22 | air |  |
| 5 | 76.39 | 6.9 | 1.80518 / 25.4 | element 3 |
| 6 | 121.92 | 47.89 | air |  |
| 7 | 132.71 | 8.2 | 1.65844 / 50.9 | element 4 |
| 8 | -197.75 | 35.03 | air |  |
| 9 | -58.77 | 2.8 | 1.74077 / 27.8 | element 5 |
| 10 | -217.33 | 10.05 | air |  |
| 11 | -190.54 | 3.1 | 1.64769 / 33.8 | element 6 |
| 12 | 297.15 | 1.84 | air |  |
| 13 | -1548.2 | 9.65 | 1.62299 / 58.2 | element 7 |
| 14 | -70.36 | 0.2 | air |  |
| 15 | 553.57 | 8.9 | 1.51633 / 64.2 | element 8 |
| 16 | -100.82 | 0 | air |  |
| 17 | infinity | 201.5 | air | stop |
| 18 | 140.07 | 13.5 | 1.51633 / 64.2 | element 9 |
| 19 | 96193.09 | 14.669563 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 104.92 | mm | 0.42 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 16, 17 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
