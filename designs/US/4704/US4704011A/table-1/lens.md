# Three-glass photographic lens corrected at four wavelengths, f = 200 mm, F/4, embodiment 1

- lens: US4704011A/table-1
- source: US4704011A
- example: Table I, in text.md
- type: camera
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 4
- half_field_deg: 6.0
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens of six elements around the stop, by Lockheed, whose focus is the same for four
wavelengths between violet and the near infrared. It uses three kinds of glass. It is well corrected
without vignetting.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.267 | 7.813 | 1.62000/62.19 |  |
| 2 | 404.783 | 3.003 | air |  |
| 3 | 67.358 | 10.034 | 1.62000/62.19 |  |
| 4 | -136.878 | 0.22 | air |  |
| 5 | -135.667 | 7.26 | 1.77250/49.62 |  |
| 6 | 38.243 | 5.927 | air |  |
| 7 | infinity | 20.293 | air | aperture stop |
| 8 | -41.821 | 3.107 | 1.55115/49.52 |  |
| 9 | 67.326 | 14.459 | 1.62000/62.19 |  |
| 10 | -59.927 | 0.133 | air |  |
| 11 | -302.375 | 4.494 | 1.62000/62.19 |  |
| 12 | -84.403 | 160.787 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | text and claims |
| bf | distance from the last surface to the image |  | 160.787 | mm | 0.5 | printed | Table I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the full field of 12 degrees; half of it is used here.
- Surfaces 9 and 10 of the patent are one cemented surface, so the numbers from there on are one
  lower here.
- The text of Table I lacks the row of surface 6. It was taken from claim 4, which prints the same
  lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
