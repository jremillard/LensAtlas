# Two-glass photographic lens corrected at four wavelengths, f = 200 mm, F/4

- lens: US4681407A/table-1
- source: US4681407A
- example: Table I, in text.md
- type: camera
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 4
- half_field_deg: 6
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens of six elements around the stop, by Lockheed, whose focus is the same for four
wavelengths between violet and the near infrared. It needs only two kinds of glass. It is well
corrected without vignetting.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.077 | 6 | 1.62000/62.19 |  |
| 2 | 151.66 | 20.109 | air |  |
| 3 | 52.142 | 10.089 | 1.62000/62.19 |  |
| 4 | -113.415 | 0.281 | air |  |
| 5 | -111.061 | 3.507 | 1.55115/49.52 |  |
| 6 | 37.67 | 8.522 | air |  |
| 7 | infinity | 18.347 | air | aperture stop |
| 8 | -40.751 | 2.658 | 1.55115/49.52 |  |
| 9 | 98.518 | 14.955 | 1.62000/62.19 |  |
| 10 | -59.425 | 13.482 | air |  |
| 11 | -395.681 | 5 | 1.62000/62.19 |  |
| 12 | -108.015 | 151.1 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | text and claim 4 |
| bf | distance from the last surface to the image |  | 151.1 | mm | 0.3 | printed | Table I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the full field of 12 degrees; half of it is used here.
- Surfaces 9 and 10 of the patent are one cemented surface, so the numbers from there on are one
  lower here.
- The table was read by an AI from the text of the patent and traced before it was taken.
