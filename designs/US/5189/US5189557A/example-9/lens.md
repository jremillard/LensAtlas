# Zoom lens, 18 elements, 36 to 341.89 mm, f/3.4 to 5.7

- lens: US5189557A/example-9
- source: US5189557A
- example: Example 9 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 341.89
- f_number: 3.4 to 5.7
- half_field_deg: 31 to 3.62
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High variable magnification range zoom lens".
It has 18 elements with spherical surfaces only. The focal length is 36 to 341.89 mm at f/3.4 to
5.7, with a half field of 31 to 3.62 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d29 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.4 | 31 | 1.77 | 36.88 | 3.32 | 20.02 | 13.19 | 46.57642 |
| 2 | 135.65 | not given | 9.06 | 49.04 | 14.79 | 15.04 | 8.29 | 17.72 | 64.14732 |
| 3 | 341.89 | 5.7 | 3.62 | 72.21 | 3.43 | 21.52 | 1.82 | 2.01 | 91.20138 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.039 | 3 | 1.834 / 37.2 | element 1 |
| 2 | 75.046 | 9 | 1.43387 / 95.1 | element 2 |
| 3 | -309.575 | 0.2 | air |  |
| 4 | 69.657 | 6.8 | 1.51633 / 64.1 | element 3 |
| 5 | 980.529 | d5 | air |  |
| 6 | 1186.981 | 1.9 | 1.83481 / 42.7 | element 4 |
| 7 | 34.704 | 6.4 | air |  |
| 8 | -94.455 | 1.5 | 1.804 / 46.6 | element 5 |
| 9 | 63.893 | 1 | air |  |
| 10 | 49.378 | 5.5 | 1.84666 / 23.9 | element 6 |
| 11 | -55.159 | 0.8 | air |  |
| 12 | -55.378 | 1.5 | 1.804 / 46.6 | element 7 |
| 13 | 68.197 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 77.79 | 3.3 | 1.618 / 63.4 | element 8 |
| 16 | -102.393 | 0.2 | air |  |
| 17 | 35.204 | 5.2 | 1.48749 / 70.2 | element 9 |
| 18 | -64.255 | 1.5 | 1.84666 / 23.9 | element 10 |
| 19 | 286.183 | d19 | air |  |
| 20 | -46.805 | 1.5 | 1.702 / 40.1 | element 11 |
| 21 | 34.964 | 3.8 | 1.84666 / 23.9 | element 12 |
| 22 | 502.251 | d22 | air |  |
| 23 | -105.567 | 3.8 | 1.6172 / 54 | element 13 |
| 24 | -37.048 | 0.2 | air |  |
| 25 | 112.024 | 3.5 | 1.60311 / 60.7 | element 14 |
| 26 | -96.575 | 0.2 | air |  |
| 27 | 46.294 | 6.5 | 1.497 / 81.6 | element 15 |
| 28 | -34.57 | 1.8 | 1.834 / 37.2 | element 16 |
| 29 | 282.399 | d29 | air |  |
| 30 | 145.053 | 3.2 | 1.69895 / 30.1 | element 17 |
| 31 | -81.176 | 1.5 | 1.804 / 46.6 | element 18 |
| 32 | 53.655 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 9 in text.md |
| f_2 | focal length | position 2 | 135.65 | mm | 0.543 | printed | Example 9 in text.md |
| f_3 | focal length | position 3 | 341.89 | mm | 1.37 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the last glass, 1.80400 / 46.6, one line too low, beside surface 32.
- The text prints the field for the wide end only. The other half fields follow from the same
  picture height, 21.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
