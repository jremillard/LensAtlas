# Eyepiece, 3 elements, 100 mm, f/3.6

- lens: US5731905A/embodiment-1
- source: US5731905A
- example: Embodiment 1, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.6
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Optical Co., Ltd. from the patent "Eyepiece lens system". It has 3 elements
with spherical surfaces only. The focal length is 100 mm at f/3.6, with a half field of 26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 97 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5017.56 | 44.07 | 1.51633 / 64.15 | element 1 |
| 2 | -92.38 | 2.03 | air |  |
| 3 | 116.76 | 71.4 | 1.58913 / 61.18 | element 2 |
| 4 | -83.64 | 10.58 | 1.80518 / 25.43 | element 3 |
| 5 | -550.15 | 45.234923 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the eye: the patent prints the eyepoint distance.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
