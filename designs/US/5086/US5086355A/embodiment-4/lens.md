# Camera lens, 7 elements, 68 mm, f/7

- lens: US5086355A/embodiment-4
- source: US5086355A
- example: Table 4 (Embodiment 4), in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 68
- f_number: 7
- half_field_deg: 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Focal length changeable lens
system". It has 7 elements with spherical surfaces only. The focal length is 68 mm at f/7, with a
half field of 17.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.02 | 3.93 | 1.78831 / 47.32 | element 1 |
| 2 | 24.66 | 1.08 | air |  |
| 3 | -44.1 | 1.3 | 1.584 / 31 | element 2 |
| 4 | 9.35 | 1.93 | air |  |
| 5 | 18.26 | 2.15 | 1.4914 / 57.8 | element 3 |
| 6 | -18.26 | 1.1 | air |  |
| 7 | infinity | 1.7 | air | stop |
| 8 | -500 | 1.85 | 1.584 / 31 | element 4 |
| 9 | -25 | 0.93 | air |  |
| 10 | -25.26 | 1 | 1.85 / 40.51 | element 5 |
| 11 | 30.54 | 0.72 | air |  |
| 12 | 19.34 | 2.59 | 1.5927 / 35.3 | element 6 |
| 13 | -13.37 | 1.05 | air |  |
| 14 | -11.77 | 0.67 | 1.805 / 40.97 | element 7 |
| 15 | -369.65 | 35.271858 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68 | mm | 0.272 | printed | lens table of Table 4 (Embodiment 4) in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
