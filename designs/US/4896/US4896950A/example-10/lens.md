# Zoom lens, 19 elements, 35.9 to 342 mm, f/4 to 5.6

- lens: US4896950A/example-10
- source: US4896950A
- example: Example 10 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.9 to 342
- f_number: 4 to 5.6
- half_field_deg: 31.5 to 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of high power varying ratio". It
has 19 elements with spherical surfaces only. The focal length is 35.9 to 342 mm at f/4 to 5.6, with
a half field of 31.5 to 3.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d28 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.9 | 4 | 31.5 | 1.55 | 50.9 | 16.07 | 33.1 | 58.83205 |
| 2 | 109.98 | not given | not given | 42.29 | 31.12 | 62.55 | 17.33 | 58.84852 |
| 3 | 342 | 5.6 | 3.5 | 69.45 | 8.61 | 93.53 | 16.14 | 58.8847 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.99 | 4 | 1.72047 / 34.7 | element 1 |
| 2 | 80.56 | 14 | 1.497 / 81.6 | element 2 |
| 3 | -260.59 | 0.1 | air |  |
| 4 | 71.56 | 8 | 1.497 / 81.6 | element 3 |
| 5 | 194.54 | d5 | air |  |
| 6 | 252.91 | 2 | 1.883 / 40.8 | element 4 |
| 7 | 26.85 | 8 | air |  |
| 8 | -80.59 | 2.7 | 1.84666 / 23.9 | element 5 |
| 9 | -79.79 | 1.5 | 1.883 / 40.8 | element 6 |
| 10 | 89.22 | 1.2 | air |  |
| 11 | 48.92 | 7 | 1.84666 / 23.9 | element 7 |
| 12 | -48.92 | 1.4 | air |  |
| 13 | -38.47 | 1.5 | 1.883 / 40.8 | element 8 |
| 14 | 463.58 | d14 | air |  |
| 15 | infinity | 0 | air | stop |
| 16 | 249.41 | 4.5 | 1.51742 / 52.4 | element 9 |
| 17 | -96.66 | 0.1 | air |  |
| 18 | 108.95 | 4.5 | 1.56384 / 60.7 | element 10 |
| 19 | -785.46 | 0.1 | air |  |
| 20 | 40.14 | 4.5 | 1.53256 / 45.9 | element 11 |
| 21 | 1015.87 | 1 | air |  |
| 22 | -311.47 | 4.8 | 1.80518 / 25.4 | element 12 |
| 23 | 43.87 | 3.8 | air |  |
| 24 | 112.87 | 4.5 | 1.53256 / 45.9 | element 13 |
| 25 | -75.22 | d25 | air |  |
| 26 | -76.49 | 4.2 | 1.80518 / 25.4 | element 14 |
| 27 | -53.27 | 2 | 1.883 / 40.8 | element 15 |
| 28 | -963.97 | d28 | air |  |
| 29 | 185.18 | 9 | 1.618 / 63.4 | element 16 |
| 30 | -60.46 | 0.1 | air |  |
| 31 | 77.23 | 7 | 1.51118 / 51 | element 17 |
| 32 | -1126.73 | 10 | air |  |
| 33 | -57.61 | 2 | 1.801 / 35 | element 18 |
| 34 | 518.66 | 5 | 1.51633 / 64.1 | element 19 |
| 35 | -108.6 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.144 | printed | Example 10 in text.md |
| f_3 | focal length | position 3 | 342 | mm | 1.37 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the third and the later values of a variable space on a line of their own, behind
  the index of the next glass or at the next surface. They were put back; three positions then have
  one image distance (within 0.05 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
