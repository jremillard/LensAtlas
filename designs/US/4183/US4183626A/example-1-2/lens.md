# Telephoto lens, 9 elements, 1000 mm, f/8

- lens: US4183626A/example-1-2
- source: US4183626A
- example: Example 1.2 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1000
- f_number: 8
- half_field_deg: 8.25
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Pilkington P. E. Limited from the patent "Lenses". It has 9 elements with
spherical surfaces only. The focal length is 1000 mm at f/8, with a half field of 8.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 73.3 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 618.814 | 13.502 | 1.6209 / 60.31 | element 1 |
| 2 | 1431.63 | 0.45 | air |  |
| 3 | 439.747 | 20.253 | 1.6425 / 57.96 | element 2 |
| 4 | -933.589 | 9.451 | 1.6131 / 44.34 | element 3 |
| 5 | 751.991 | 0.45 | air |  |
| 6 | 348.385 | 20.253 | 1.6425 / 57.96 | element 4 |
| 7 | -1172.248 | 9.452 | 1.6131 / 44.34 | element 5 |
| 8 | 552.375 | 122.105 | air |  |
| 9 | -41955.367 | 12.377 | 1.691 / 54.78 | element 6 |
| 10 | -294.407 | 9.001 | 1.65412 / 39.63 | element 7 |
| 11 | 220.165 | 123.095 | air |  |
| 12 | -29230.328 | 9.452 | 1.62606 / 38.96 | element 8 |
| 13 | 286.063 | 22.504 | 1.7495 / 34.95 | element 9 |
| 14 | -907.402 | 577.361 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1000 | mm | 4 | printed | Example 1.2 in text.md |
| bf | paraxial focus from the last surface |  | 577.361 | mm | 0.1 | printed | Example 1.2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed "degrees field of view" (16.5) is read as the full field.
- The table was read by an AI from the text of the patent and traced before it was taken.
