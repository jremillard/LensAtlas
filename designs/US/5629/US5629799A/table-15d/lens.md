# Telephoto lens, 9 elements, 293.1 mm, f/2.9

- lens: US5629799A/table-15d
- source: US5629799A
- example: Table 15D in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.1
- f_number: 2.9
- half_field_deg: 4.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Chromatic aberration
correcting element and its application". It has 9 elements with spherical surfaces only. The focal
length is 293.1 mm at f/2.9, with a half field of 4.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.152 | 14.8 | 1.497 / 81.6 | element 1 |
| 2 | -1148.125 | 2 | air |  |
| 3 | 111.252 | 11.8 | 1.497 / 81.6 | element 2 |
| 4 | 440 | 10.33 | air |  |
| 5 | infinity | 5.5 | 1.72047 / 34.7 | element 3 |
| 6 | 180.59 | 49.79 | air |  |
| 7 | 86.7 | 3 | 1.79952 / 42.2 | element 4 |
| 8 | 42.69 | 14.5 | 1.62041 / 60.3 | element 5 |
| 9 | 496.238 | 9.73 | air |  |
| 10 | -585.886 | 5 | 1.80518 / 25.4 | element 6 |
| 11 | -97.81 | 3.2 | 1.58875 / 51.2 | element 7 |
| 12 | 50.63 | 60.11 | air |  |
| 13 | 96.2 | 6.6 | 1.6968 / 55.5 | element 8 |
| 14 | -80 | 2.7 | 1.53172 / 48.9 | element 9 |
| 15 | 113.576 | 8.67 | air |  |
| 16 | infinity | 2 | 1.51633 / 64.1 |  |
| 17 | infinity | 71.987201 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.1 | mm | 1.17 | printed | lens table of Table 15D in text.md |
| bf | paraxial focus from the last surface of the table |  | 72 | mm | 0.288 | printed | lens table of Table 15D in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the comparison design without a diffraction element, for Example 4D.
- The table calls the value 2.9 "NA". It is the F-number: the first lens of the sister design is
  told to have an effective radius of 52.3 mm at "NA = 2.8", and 293.1 / 2.8 is twice that.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
