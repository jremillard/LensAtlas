# Camera lens, 9 elements, 100 mm, f/0.8

- lens: US4178075A/example-1
- source: US4178075A
- example: Example 1, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 0.8
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pilkington P. E. Limited from the patent "Lenses with distortion". It has 9
elements with spherical surfaces only. The focal length is 100 mm at f/0.8, with a half field of 20
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 13.66 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 186.739 | 12.374 | 1.788309 / 47.39 | element 1 |
| 2 | 730.801 | 0.99 | air |  |
| 3 | 112.084 | 21.778 | 1.788309 / 47.39 | element 2 |
| 4 | infinity | 6.827 | 1.698951 / 30.07 | element 3 |
| 5 | 103.252 | 24.252 | air |  |
| 6 | -117.029 | 6.48 | 1.7484 / 27.71 | element 4 |
| 7 | 242.508 | 18.808 | 1.788309 / 47.39 | element 5 |
| 8 | -177.686 | 21.782 | air |  |
| 9 | 72.84 | 17.224 | 1.69734 / 56.19 | element 6 |
| 10 | 377.704 | 22.563 | air |  |
| 11 | 79.802 | 20.491 | 1.69734 / 56.19 | element 7 |
| 12 | -79.802 | 5.4 | 1.698951 / 30.07 | element 8 |
| 13 | 202.9 | 11.047 | air |  |
| 14 | -66.238 | 4.356 | 1.805182 / 25.43 | element 9 |
| 15 | infinity | 2.974548 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
