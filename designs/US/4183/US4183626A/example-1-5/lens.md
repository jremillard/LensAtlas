# Telephoto lens, 9 elements, 1000 mm, f/8

- lens: US4183626A/example-1-5
- source: US4183626A
- example: Example 1.5 in text.md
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
- Stop: 65.1 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 574.378 | 15.874 | 1.56384 / 60.8 | element 1 |
| 2 | -4226.62 | 0.937 | air |  |
| 3 | 346.447 | 23.2 | 1.56384 / 60.8 | element 2 |
| 4 | -1149.73 | 11.013 | 1.55115 / 49.68 | element 3 |
| 5 | 417.488 | 0.937 | air |  |
| 6 | 263.895 | 21.002 | 1.56384 / 60.8 | element 4 |
| 7 | -797.303 | 10.31 | 1.55115 / 49.68 | element 5 |
| 8 | 379.144 | 72.279 | air |  |
| 9 | -14527.902 | 12.943 | 1.6405 / 60.1 | element 6 |
| 10 | -210.254 | 8.904 | 1.6134 / 44.3 | element 7 |
| 11 | 211.793 | 158.036 | air |  |
| 12 | -1393.439 | 10.257 | 1.51112 / 60.41 | element 8 |
| 13 | 487.395 | 24.421 | 1.68273 / 44.5 | element 9 |
| 14 | -656.613 | 591.834 | air |  |
| 15 | infinity | 6.105 | 1.52249 / 59.48 |  |
| 16 | infinity | 0.02488298 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1000 | mm | 4 | printed | Example 1.5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed "degrees field of view" (17.2) is read as the full field.
- The last element is the glass plate that carries the film; the image lies on its back. The last
  thickness is the paraxial focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
