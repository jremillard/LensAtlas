# Zoom lens, 13 elements, 5.15 to 14.55 mm, f/1.6 to 2.7

- lens: US5253113A/example-2
- source: US5253113A
- example: Example 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 14.55
- f_number: 1.6 to 2.7
- half_field_deg: 37.85 to 15.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle zoom lens having five lens units".
It has 13 elements with spherical surfaces only. The focal length is 5.15 to 14.55 mm at f/1.6 to
2.7, with a half field of 37.85 to 15.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d9 | d14 | d18 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 1.6 | 37.85 | 13.51 | 14.87 | 2.7 | 13.01 | 2 | 10.52701 |
| 2 | 9.49 | not given | not given | 17.36 | 2.49 | 10.03 | 6.73 | 9.48 | 10.52719 |
| 3 | 14.55 | 2.7 | 15.35 | 11.84 | 2.32 | 14.92 | 2.54 | 14.47 | 10.53324 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.43 | 4 | 1.834 / 37.2 | element 1 |
| 2 | 289.18 | 0.15 | air |  |
| 3 | 25.71 | 1.7 | 1.7725 / 49.6 | element 2 |
| 4 | 13.04 | 6.86 | air |  |
| 5 | 45.22 | 1.5 | 1.7725 / 49.6 | element 3 |
| 6 | 17.66 | d6 | air |  |
| 7 | -22.78 | 0.8 | 1.7725 / 49.6 | element 4 |
| 8 | 14.99 | 2.5 | 1.84666 / 23.8 | element 5 |
| 9 | 125.78 | d9 | air |  |
| 10 | 61.26 | 0.8 | 1.84666 / 23.8 | element 6 |
| 11 | 14 | 4.2 | 1.53172 / 48.9 | element 7 |
| 12 | -39.38 | 0.15 | air |  |
| 13 | 22.13 | 3.5 | 1.6968 / 55.5 | element 8 |
| 14 | -44.02 | d14 | air |  |
| 15 | infinity | 2.2 | air | stop |
| 16 | -35.35 | 0.8 | 1.7725 / 49.6 | element 9 |
| 17 | 10.95 | 2.8 | 1.76182 / 26.5 | element 10 |
| 18 | 30.17 | d18 | air |  |
| 19 | 34.11 | 3.4 | 1.6968 / 55.5 | element 11 |
| 20 | -27.34 | 0.15 | air |  |
| 21 | 21.96 | 5.2 | 1.60311 / 60.7 | element 12 |
| 22 | -15.61 | 0.8 | 1.84666 / 23.8 | element 13 |
| 23 | -286.33 | d23 | air |  |
| 24 | infinity | 6 | 1.51633 / 64.1 | filter or cover plate |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 9.49 | mm | 0.038 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 14.55 | mm | 0.0582 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
