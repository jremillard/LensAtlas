# Telephoto lens, 8 elements, 1000 mm, f/8

- lens: US4183626A/example-2-1
- source: US4183626A
- example: Example 2.1 in text.md
- type: telephoto lens
- elements: 8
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

A telephoto lens by Pilkington P. E. Limited from the patent "Lenses". It has 8 elements with
spherical surfaces only. The focal length is 1000 mm at f/8, with a half field of 8.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 63.8 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 571.386 | 14.063 | 1.55671 / 58.65 | element 1 |
| 2 | -10616.463 | 0.938 | air |  |
| 3 | 357.565 | 22.97 | 1.60311 / 60.6 | element 2 |
| 4 | -575.682 | 11.016 | 1.55115 / 49.68 | element 3 |
| 5 | 407.93 | 0.938 | air |  |
| 6 | 265.88 | 21.008 | 1.60311 / 60.6 | element 4 |
| 7 | -740.998 | 10.313 | 1.55115 / 49.68 | element 5 |
| 8 | 370.893 | 75.111 | air |  |
| 9 | -2797.902 | 12.188 | 1.60311 / 60.6 | element 6 |
| 10 | -215.891 | 8.907 | 1.6134 / 44.3 | element 7 |
| 11 | 219.566 | 193.549 | air |  |
| 12 | -3839.145 | 14.063 | 1.75693 / 31.8 | element 8 |
| 13 | -628.03 | 559.553 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1000 | mm | 4 | printed | Example 2.1 in text.md |
| bf | paraxial focus from the last surface |  | 559.553 | mm | 0.1 | printed | Example 2.1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed "degrees field of view" (17.2) is read as the full field.
- The table was read by an AI from the text of the patent and traced before it was taken.
