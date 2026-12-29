# Camera lens, 7 elements, 100 mm, f/3.5

- lens: US4645312A/embodiment-1
- source: US4645312A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 35
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.5365 | 5.8088 | 1.816 / 46.62 | element 1 |
| 2 | 53.2225 | 0.3335 | air |  |
| 3 | 31.316 | 8.3383 | 1.816 / 46.62 | element 2 |
| 4 | 50.8091 | 4.3359 | air |  |
| 5 | 182.327 | 2.9044 | 1.76182 / 26.55 | element 3 |
| 6 | 25.7941 | 2.5559 | air |  |
| 7 | 39.6304 | 7.8127 | 1.72 / 46.03 | element 4 |
| 8 | -80.2598 | 2.9174 | 1.51633 / 64.15 | element 5 |
| 9 | 118.9013 | 2.3235 | air |  |
| 10 | infinity | 10.8922 | air | stop |
| 11 | 447.5011 | 8.3328 | 1.7725 / 49.66 | element 6 |
| 12 | -212.8122 | 3.9982 | air |  |
| 13 | -65.0478 | 6.6671 | 1.5927 / 35.29 | element 7 |
| 14 | -87.3047 | 43.707614 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Field: the text gives a full angle of about 70 degrees for the lenses of this invention, not for
  this table alone.
