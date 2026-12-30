# Telephoto lens, 10 elements, 200 mm, f/1.86

- lens: US4852984A/example-9
- source: US4852984A
- example: Example 9, in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity and finite
- focal_length_mm: 200
- f_number: 1.86
- half_field_deg: 6.15
- magnification: -0.0909
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Telephoto lens of large aperture ratio".
It has 10 elements with spherical surfaces only. The focal length is 200 mm at f/1.86, with a half
field of 6.15 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d10 | d13 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 200 | 1.86 | 6.15 | infinity | 0 | 21 | 32.2 | 72.089219 |
| 2 | not given | not given | not given | 2265.501 | -0.0909 | 35.49 | 17.71 | 72.085717 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.12 | 19 | 1.497 / 81.6 | element 1 |
| 2 | -430.59 | 0.72 | air |  |
| 3 | 89.981 | 13.2 | 1.497 / 81.6 | element 2 |
| 4 | 255.652 | 6 | air |  |
| 5 | -704.106 | 4.7 | 1.65412 / 39.7 | element 3 |
| 6 | 110.405 | 18 | air |  |
| 7 | 67.274 | 15.55 | 1.497 / 81.6 | element 4 |
| 8 | 502.839 | 0.5 | air |  |
| 9 | 44.766 | 4.5 | 1.6968 / 55.5 | element 5 |
| 10 | 34.941 | d10 | air |  |
| 11 | -1069.676 | 6 | 1.84666 / 23.9 | element 6 |
| 12 | -106.363 | 2.5 | 1.6134 / 43.8 | element 7 |
| 13 | 57.199 | d13 | air |  |
| 14 | -35.135 | 4.4 | 1.65412 / 39.7 | element 8 |
| 15 | -475.931 | 8.49 | 1.6516 / 58.6 | element 9 |
| 16 | -42.493 | 0.15 | air |  |
| 17 | 96.893 | 5.5 | 1.618 / 63.4 | element 10 |
| 18 | -241.315 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200.0 | mm | 0.8 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Position 2 is the near setting at 2.5 m. The 2.5 m are taken as the distance from the object to
  the film; then the image stays where it is for infinity. The magnification is not printed; it is
  calculated.
