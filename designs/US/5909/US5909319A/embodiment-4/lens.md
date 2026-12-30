# Telephoto lens, 15 elements, 200 mm, f/4

- lens: US5909319A/embodiment-4
- source: US5909319A
- example: Embodiment 4, in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 4
- half_field_deg: 6.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Long focal length macrolens system". It has
15 elements with spherical surfaces only. The focal length is 200 mm at f/4, with a half field of
6.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 238.742 | 2.5 | 1.80454 / 39.6 | element 1 |
| 2 | 85.61 | 7 | 1.49782 / 82.6 | element 2 |
| 3 | -198 | 0.3 | air |  |
| 4 | 72.2 | 6 | 1.49782 / 82.6 | element 3 |
| 5 | 326.39 | 6.5 | air |  |
| 6 | 79 | 3.1 | 1.79631 / 40.9 | element 4 |
| 7 | 39.7 | 8.8 | 1.603 / 65.5 | element 5 |
| 8 | 5606.865 | 6.6619 | air |  |
| 9 | 251.151 | 1.8 | 1.6172 / 54 | element 6 |
| 10 | 31.457 | 2.8 | 1.80411 / 46.4 | element 7 |
| 11 | 37 | 2.5 | 1.80454 / 39.6 | element 8 |
| 12 | 65.099 | 3.8799 | air |  |
| 13 | -125 | 1.5 | 1.80411 / 46.4 | element 9 |
| 14 | 166 | 4.4 | 1.79504 / 28.6 | element 10 |
| 15 | -66 | 1.7 | 1.64 / 60 | element 11 |
| 16 | 49.557 | 44.9805 | air |  |
| 17 | 1040.563 | 2 | 1.68893 / 31.2 | element 12 |
| 18 | 66.1 | 6 | 1.62041 / 60.3 | element 13 |
| 19 | -60.023 | 46.5 | air |  |
| 20 | -67.7 | 2.5 | 1.76684 / 46.8 | element 14 |
| 21 | 6038.104 | 0.4 | air |  |
| 22 | 114.602 | 5 | 1.54814 / 45.9 | element 15 |
| 23 | -146.457 | 56.4492 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 8, 12, 16 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
