# Camera lens, 3 elements, 30.5 mm, f/4.8

- lens: US5568322A/table-1
- source: US5568322A
- example: Table 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 30.5
- f_number: 4.8
- half_field_deg: not given
- magnification: -0.112
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Image forming lens system". It
has 3 elements with spherical surfaces only. The focal length is 30.5 mm at f/4.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at a distance of 301.795 from surface 1.
- Stop: 0.235 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.34.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.873 | 3.6 | 1.71615 / 53.9 | element 1 |
| 2 | 13.57 | 0.84 | air |  |
| 3 | -19.975 | 0.51 | 1.72311 / 29.5 | element 2 |
| 4 | 9.8 | 0.47 | air |  |
| 5 | 16.042 | 2.6 | 1.81077 / 40.9 | element 3 |
| 6 | -16.042 | 28.878 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.5 | mm | 0.122 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.112, like the distance of the
  image.
- The stop is a thin ring or a coating between the second and the third lens; the text gives only
  the space.
