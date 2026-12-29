# Camera lens, 6 elements, 100 mm, f/3.5

- lens: US4645312A/embodiment-3
- source: US4645312A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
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

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 6
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 35
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.9452 | 7.3333 | 1.883 / 40.76 | element 1 |
| 2 | 48.7535 | 0.3333 | air |  |
| 3 | 35.9194 | 7 | 1.883 / 40.76 | element 2 |
| 4 | 57.7933 | 4.6667 | air |  |
| 5 | 596.2729 | 2.9026 | 1.84666 / 23.88 | element 3 |
| 6 | 32.2834 | 2.5543 | air |  |
| 7 | 51.1059 | 9.9157 | 1.72 / 41.98 | element 4 |
| 8 | -284.3712 | 1.4667 | air |  |
| 9 | infinity | 10.9788 | air | stop |
| 10 | 623.4936 | 15.6985 | 1.8061 / 40.95 | element 5 |
| 11 | -87.3058 | 5.3328 | air |  |
| 12 | -50.1661 | 4.6822 | 1.58267 / 46.33 | element 6 |
| 13 | -250.0457 | 40.262244 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Field: the text gives a full angle of about 70 degrees for the lenses of this invention, not for
  this table alone.
