# Camera lens, 3 elements, 29.61 mm, f/8

- lens: US5412510A/embodiment-2
- source: US5412510A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 29.61
- f_number: 8
- half_field_deg: not given
- magnification: -0.112
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Imaging optical system for
compensating change of temperature". It has 3 elements with spherical surfaces only. The focal
length is 29.61 mm at f/8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 284.052 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the rear face of the cover glass, surface 8.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.205 | 6 | 1.49186 / 57.4 | element 1 |
| 2 | -64.814 | 3.3 | air |  |
| 3 | -9.494 | 0.8 | 1.58547 / 29.9 | element 2 |
| 4 | 20.936 | 1.53 | air |  |
| 5 | 121.981 | 2.07 | 1.7725 / 49.6 | element 3 |
| 6 | -10.483 | 28.88 | air |  |
| 7 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 8 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.61 | mm | 0.118 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.112, like the distance of the
  image.
- This is Example 1 of the second embodiment, Table 4. The focal length is printed for the e line
  (546 nm), the indices are for the d line; the table gives 29.6 mm at the d line. Surfaces 7 and 8
  are the cover glass of the sensor.
