# Zoom lens, 20 elements, 36 to 342 mm, f/4 to 5.6

- lens: US4896950A/example-4
- source: US4896950A
- example: Example 4 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 342
- f_number: 4 to 5.6
- half_field_deg: 31 to 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of high power varying ratio". It
has 20 elements with spherical surfaces only. The focal length is 36 to 342 mm at f/4 to 5.6, with a
half field of 31 to 3.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d15 | d27 | d30 | d38 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 4 | 31 | 1.57 | 53.44 | 8.77 | 6.66 | 38.65 | 42.85207 |
| 2 | 108.05 | not given | not given | 30.64 | 26.7 | 5.93 | 34.07 | 35.8 | 42.83932 |
| 3 | 342 | 5.6 | 3.6 | 54.42 | 9.32 | 1.19 | 56.5 | 31.37 | 42.90873 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.76 | 2.8 | 1.80518 / 25.4 | element 1 |
| 2 | 64 | 9 | 1.43387 / 95.1 | element 2 |
| 3 | -819.14 | 0.1 | air |  |
| 4 | 59.71 | 7.5 | 1.497 / 81.6 | element 3 |
| 5 | 183.17 | d5 | air |  |
| 6 | 134.55 | 1.74 | 1.883 / 40.8 | element 4 |
| 7 | 21.56 | 7.66 | air |  |
| 8 | -68.02 | 1.04 | 1.883 / 40.8 | element 5 |
| 9 | 54.88 | 2.59 | 1.80518 / 25.4 | element 6 |
| 10 | 140.61 | 0.17 | air |  |
| 11 | 39.84 | 6.52 | 1.84666 / 23.9 | element 7 |
| 12 | -47.93 | 1.7 | air |  |
| 13 | -35.53 | 1.19 | 1.883 / 40.8 | element 8 |
| 14 | 162.61 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 100.45 | 3.8 | 1.51118 / 51 | element 9 |
| 17 | -122.46 | 0.1 | air |  |
| 18 | 63.04 | 3.79 | 1.49388 / 66.1 | element 10 |
| 19 | 1925.58 | 0.1 | air |  |
| 20 | 43.21 | 4.74 | 1.48749 / 70.2 | element 11 |
| 21 | 157.89 | 0.93 | air |  |
| 22 | 147.32 | 3.72 | 1.84666 / 23.9 | element 12 |
| 23 | 35.13 | 2.79 | air |  |
| 24 | 163.08 | 3.72 | 1.51118 / 51 | element 13 |
| 25 | -113.38 | 0.09 | air |  |
| 26 | 69.45 | 3.72 | 1.51118 / 51 | element 14 |
| 27 | -523.22 | d27 | air |  |
| 28 | -86.47 | 2.6 | 1.883 / 40.8 | element 15 |
| 29 | 80 | 3.2 | 1.80518 / 25.4 | element 16 |
| 30 | -772.3 | d30 | air |  |
| 31 | -1037.35 | 6 | 1.51118 / 51 | element 17 |
| 32 | -39.64 | 0.1 | air |  |
| 33 | 85.9 | 5 | 1.51118 / 51 | element 18 |
| 34 | -125.81 | 3.5 | air |  |
| 35 | -43.92 | 2 | 1.8061 / 40.9 | element 19 |
| 36 | 47.35 | 0.2 | air |  |
| 37 | 52.59 | 5.5 | 1.50137 / 56.4 | element 20 |
| 38 | -85.63 | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 342 | mm | 1.37 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 20 is printed "R20 32 43.21" in the text; the equal sign was misread. Focal lengths are
  from table 4 of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
