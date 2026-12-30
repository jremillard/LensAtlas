# Telephoto lens, 9 elements, 1000 mm, f/8

- lens: US4183626A/example-1-4
- source: US4183626A
- example: Example 1.4 in text.md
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
- Stop: 50.6 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 578.008 | 15.874 | 1.60311 / 60.6 | element 1 |
| 2 | -7066.554 | 0.937 | air |  |
| 3 | 315.448 | 23.201 | 1.55232 / 63.46 | element 2 |
| 4 | -546.623 | 11.013 | 1.52944 / 51.68 | element 3 |
| 5 | 396.609 | 0.937 | air |  |
| 6 | 234.813 | 21.003 | 1.55232 / 63.46 | element 4 |
| 7 | -606.08 | 10.31 | 1.52944 / 51.68 | element 5 |
| 8 | 366.945 | 56.213 | air |  |
| 9 | 2232.155 | 12.944 | 1.6425 / 57.96 | element 6 |
| 10 | -361.749 | 8.904 | 1.6134 / 44.3 | element 7 |
| 11 | 181.98 | 239.022 | air |  |
| 12 | -1815.223 | 10.257 | 1.58267 / 46.47 | element 8 |
| 13 | 24920.426 | 19.404 | 1.69895 / 30.07 | element 9 |
| 14 | -719.289 | 480.735 | air |  |
| 15 | infinity | 6.106 | 1.52249 / 59.48 |  |
| 16 | infinity | 0.1090346 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1000 | mm | 4 | printed | Example 1.4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed "degrees field of view" (17.2) is read as the full field.
- The last element is the glass plate that carries the film; the image lies on its back. The last
  thickness is the paraxial focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
