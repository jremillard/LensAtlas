# Camera lens, 4 elements, 30.6 mm, f/4

- lens: US5568322A/example-2
- source: US5568322A
- example: Example 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 30.6
- f_number: 4
- half_field_deg: not given
- magnification: -0.112
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image forming lens system". It
has 4 elements with spherical surfaces only. The focal length is 30.6 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at a distance of 301.973 from surface 1.
- Stop: 0.33 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.34.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.977 | 4 | 1.77621 / 49.6 | element 1 |
| 2 | 15.822 | 1.12 | air |  |
| 3 | -25.521 | 0.5 | 1.70443 / 30.1 | element 2 |
| 4 | 10.21 | 0.66 | air |  |
| 5 | 18.122 | 0.62 | 1.79191 / 25.7 | element 3 |
| 6 | 8.503 | 3.1 | 1.80642 / 35 | element 4 |
| 7 | -19.043 | 28.123 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.6 | mm | 0.122 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.112, like the distance of the
  image.
- The stop is a thin ring or a coating between the second and the third lens; the text gives only
  the space.
