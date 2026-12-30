# Zoom lens, 19 elements, 36 to 314.39 mm, f/4 to 5.6

- lens: US4896950A/example-18
- source: US4896950A
- example: Example 18 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 314.39
- f_number: 4 to 5.6
- half_field_deg: 31 to 3.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of high power varying ratio". It
has 19 elements with spherical surfaces only. The focal length is 36 to 314.39 mm at f/4 to 5.6,
with a half field of 31 to 3.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d28 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 4 | 31 | 2.1 | 40.3 | 3.2 | 30.6 | 80.67021 |
| 2 | 116.71 | not given | not given | 39.2 | 22.9 | 44.3 | 7 | 80.54255 |
| 3 | 314.39 | 5.6 | 3.9 | 60.9 | 3.1 | 68.3 | 2.8 | 80.30016 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.27 | 3.53 | 1.72047 / 34.7 | element 1 |
| 2 | 67.5 | 12.06 | 1.497 / 81.6 | element 2 |
| 3 | -982.44 | 0.09 | air |  |
| 4 | 64.9 | 8.82 | 1.497 / 81.6 | element 3 |
| 5 | 350.65 | d5 | air |  |
| 6 | 82.19 | 2 | 1.883 / 40.8 | element 4 |
| 7 | 22.93 | 6.5 | air |  |
| 8 | -101 | 1.5 | 1.883 / 40.8 | element 5 |
| 9 | 69.56 | 1.8 | air |  |
| 10 | 45.33 | 4 | 1.84666 / 23.9 | element 6 |
| 11 | -175 | 2.8 | air |  |
| 12 | -36.18 | 1.5 | 1.883 / 40.8 | element 7 |
| 13 | 89.43 | 4 | 1.84666 / 23.9 | element 8 |
| 14 | -97.99 | d14 | air |  |
| 15 | -618.02 | 4 | 1.53256 / 45.9 | element 9 |
| 16 | -90.34 | 0.1 | air |  |
| 17 | 126.34 | 4 | 1.53256 / 45.9 | element 10 |
| 18 | -441.99 | 0.1 | air |  |
| 19 | 71.98 | 4 | 1.49388 / 66.1 | element 11 |
| 20 | 607.37 | 0.1 | air |  |
| 21 | 42.15 | 4 | 1.51742 / 52.4 | element 12 |
| 22 | 423.06 | 6 | 1.84666 / 23.9 | element 13 |
| 23 | 40.13 | 3.5 | air |  |
| 24 | 208.89 | 4.5 | 1.755 / 52.3 | element 14 |
| 25 | -125.85 | d25 | air |  |
| 26 | -65.76 | 5.22 | 1.84666 / 23.9 | element 15 |
| 27 | -30.58 | 1.57 | 1.883 / 40.8 | element 16 |
| 28 | -1143.97 | d28 | air |  |
| 29 | 4597.59 | 5.53 | 1.816 / 46.6 | element 17 |
| 30 | -65.08 | 1.01 | air |  |
| 31 | 116.34 | 9.06 | 1.49388 / 66.1 | element 18 |
| 32 | -53.01 | 2.21 | 1.84666 / 23.9 | element 19 |
| 33 | -188.91 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the table prints -89.43 for radius 13. With +89.43 the image stays in one place (within
  0.4 mm instead of 13 mm), and the ratios of table 7 follow: f1/FT = 0.37, |f2/FT| = 0.073, |f3/f2|
  = 2.28.
- The patent prints only F = 36 for the shortest focal length. The numbers give 35.99, 116.7 and
  314.4.
- The table was read by an AI from the text of the patent and traced before it was taken.
