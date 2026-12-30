# Telephoto lens, 9 elements, 1000 mm, f/8

- lens: US4183626A/example-1-3
- source: US4183626A
- example: Example 1.3 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1000
- f_number: 8
- half_field_deg: 8.6
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Pilkington P. E. Limited from the patent "Lenses". It has 9 elements with
spherical surfaces only. The focal length is 1000 mm at f/8, with a half field of 8.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 576.371 | 14.064 | 1.55671 / 58.65 | element 1 |
| 2 | infinity | 0.938 | air |  |
| 3 | 359.618 | 22.972 | 1.60311 / 60.6 | element 2 |
| 4 | -715.098 | 11.017 | 1.52944 / 51.68 | element 3 |
| 5 | 377.482 | 0.938 | air |  |
| 6 | 271.054 | 23.441 | 1.60311 / 60.6 | element 4 |
| 7 | -957.2 | 10.314 | 1.52944 / 51.68 | element 5 |
| 8 | 345.959 | 92.046 | air | stop |
| 9 | -2119.242 | 12.189 | 1.60729 / 59.46 | element 6 |
| 10 | -202.105 | 8.907 | 1.65412 / 39.63 | element 7 |
| 11 | 244.869 | 156.649 | air |  |
| 12 | -3164.588 | 11.134 | 1.56384 / 60.8 | element 8 |
| 13 | 630.793 | 22.902 | 1.70181 / 41.01 | element 9 |
| 14 | -557.93 | 580.918 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1000 | mm | 4 | printed | Example 1.3 in text.md |
| bf | paraxial focus from the last surface |  | 580.918 | mm | 0.1 | printed | Example 1.3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed "degrees field of view" (17.2) is read as the full field.
- The table was read by an AI from the text of the patent and traced before it was taken.
