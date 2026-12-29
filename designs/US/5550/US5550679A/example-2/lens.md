# Zoom projection lens, 9 elements, 104.27 mm, f/3.6

- lens: US5550679A/example-2
- source: US5550679A
- example: Example 2, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 104.27
- f_number: 3.6
- half_field_deg: 28.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Projection lens apparatus having a
plurality of lens groups to perform zooming". It has 9 elements with spherical surfaces only. The
focal length is 104.27 mm at f/3.6, with a half field of 28.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.87 | 3.6 | 1.51633 / 64.2 | element 1 |
| 2 | 55.33 | 10.2 | air |  |
| 3 | -1307.57 | 3.2 | 1.51633 / 64.2 | element 2 |
| 4 | 65.22 | 18.68 | air |  |
| 5 | 75.12 | 6.22 | 1.74077 / 27.8 | element 3 |
| 6 | 121.27 | 49.9 | air |  |
| 7 | 136.24 | 7.7 | 1.66672 / 48.3 | element 4 |
| 8 | -169.24 | 30.1 | air |  |
| 9 | -61.44 | 2.8 | 1.72825 / 28.5 | element 5 |
| 10 | -194.22 | 14.19 | air |  |
| 11 | -139.81 | 3.1 | 1.64769 / 33.8 | element 6 |
| 12 | 286.17 | 2.03 | air |  |
| 13 | -983.59 | 9.47 | 1.51633 / 64.2 | element 7 |
| 14 | -62.8 | 0.2 | air |  |
| 15 | 302.61 | 8.71 | 1.51633 / 64.2 | element 8 |
| 16 | -108.03 | 0 | air |  |
| 17 | infinity | 198 | air | stop |
| 18 | 140 | 12 | 1.51633 / 64.2 | element 9 |
| 19 | infinity | 14.944168 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 104.27 | mm | 0.417 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 16, 17 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
