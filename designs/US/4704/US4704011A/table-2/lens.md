# Three-glass photographic lens corrected at four wavelengths, f = 200 mm, F/5, embodiment 2

- lens: US4704011A/table-2
- source: US4704011A
- example: Table II, in text.md
- type: camera
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 5
- half_field_deg: 10.0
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
- Half field: 10.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.148 | 8 | 1.62000/62.19 |  |
| 2 | 260.969 | 5.197 | air |  |
| 3 | 56.587 | 10.509 | 1.62000/62.19 |  |
| 4 | -224.813 | 0.233 | air |  |
| 5 | -248.416 | 4.263 | 1.77250/49.62 |  |
| 6 | 37.451 | 8.74 | air |  |
| 7 | infinity | 18.323 | air | aperture stop |
| 8 | -33.418 | 3.072 | 1.55115/49.52 |  |
| 9 | 87.482 | 10.31 | 1.62000/62.19 |  |
| 10 | -45.855 | 0.141 | air |  |
| 11 | -180.385 | 4.391 | 1.62000/62.19 |  |
| 12 | -70.484 | 168.078 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | text and claims |
| bf | distance from the last surface to the image |  | 168.078 | mm | 0.5 | printed | Table II |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the full field of 20 degrees; half of it is used here.
- Surfaces 9 and 10 of the patent are one cemented surface, so the numbers from there on are one
  lower here.
- The table was read by an AI from the text of the patent and traced before it was taken.
