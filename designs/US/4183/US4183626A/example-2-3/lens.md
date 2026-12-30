# Telephoto lens, 8 elements, 1000 mm, f/8

- lens: US4183626A/example-2-3
- source: US4183626A
- example: Example 2.3 in text.md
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
- Stop: 60.6 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 497.531 | 14.05 | 1.48749 / 70.41 | element 1 |
| 2 | -5924.95 | 0.937 | air |  |
| 3 | 357.638 | 22.948 | 1.60311 / 60.6 | element 2 |
| 4 | -551.772 | 11.005 | 1.55115 / 49.68 | element 3 |
| 5 | 408.826 | 0.937 | air |  |
| 6 | 267.246 | 23.416 | 1.60311 / 60.6 | element 4 |
| 7 | -968.524 | 10.303 | 1.55115 / 49.68 | element 5 |
| 8 | 371.725 | 71.342 | air |  |
| 9 | -2455.218 | 12.176 | 1.60311 / 60.6 | element 6 |
| 10 | -352.249 | 8.898 | 1.6134 / 44.3 | element 7 |
| 11 | 216.079 | 181.323 | air |  |
| 12 | -4183.931 | 15.863 | 1.7495 / 34.95 | element 8 |
| 13 | -628.166 | 566.361 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1000 | mm | 4 | printed | Example 2.3 in text.md |
| bf | paraxial focus from the last surface |  | 566.361 | mm | 0.1 | printed | Example 2.3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed "degrees field of view" (17.2) is read as the full field.
- The table was read by an AI from the text of the patent and traced before it was taken.
