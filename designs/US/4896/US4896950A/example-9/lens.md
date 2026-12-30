# Zoom lens, 19 elements, 36 to 342 mm, f/4 to 5.6

- lens: US4896950A/example-9
- source: US4896950A
- example: Example 9 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 342
- f_number: 4 to 5.6
- half_field_deg: 31.5 to 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of high power varying ratio". It
has 19 elements with spherical surfaces only. The focal length is 36 to 342 mm at f/4 to 5.6, with a
half field of 31.5 to 3.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d25 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 4 | 31.5 | 1.69 | 45.88 | 8.04 | 43.12 | 74.16555 |
| 2 | 109.28 | not given | not given | 42.42 | 28.03 | 47.52 | 12.14 | 74.19616 |
| 3 | 342 | 5.6 | 3.5 | 69.58 | 5.78 | 73.84 | 1.81 | 74.41423 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.05 | 4 | 1.72047 / 34.7 | element 1 |
| 2 | 77.6 | 14 | 1.497 / 81.6 | element 2 |
| 3 | -507.72 | 0.1 | air |  |
| 4 | 67.03 | 8 | 1.497 / 81.6 | element 3 |
| 5 | 233.39 | d5 | air |  |
| 6 | 135.96 | 2 | 1.883 / 40.8 | element 4 |
| 7 | 25.09 | 8 | air |  |
| 8 | -60.4 | 2.7 | 1.84666 / 23.9 | element 5 |
| 9 | -40.19 | 1.5 | 1.883 / 40.8 | element 6 |
| 10 | 198.83 | 1.2 | air |  |
| 11 | 59.81 | 7 | 1.84666 / 23.9 | element 7 |
| 12 | -59.81 | 1.4 | air |  |
| 13 | -42.37 | 1.5 | 1.883 / 40.8 | element 8 |
| 14 | 18662.74 | d14 | air |  |
| 15 | infinity | 0 | air | stop |
| 16 | 155.24 | 4.3 | 1.48749 / 70.2 | element 9 |
| 17 | -96.4 | 0.1 | air |  |
| 18 | 489.85 | 4.3 | 1.48749 / 70.2 | element 10 |
| 19 | -89 | 0.1 | air |  |
| 20 | 293.03 | 6.7 | 1.51112 / 60.5 | element 11 |
| 21 | -40.95 | 1.91 | 1.80518 / 25.4 | element 12 |
| 22 | -83.55 | d22 | air |  |
| 23 | -93.73 | 4.42 | 1.80518 / 25.4 | element 13 |
| 24 | -34.18 | 2.1 | 1.883 / 40.8 | element 14 |
| 25 | -2348.17 | d25 | air |  |
| 26 | -3723.52 | 2.4 | 1.72825 / 28.5 | element 15 |
| 27 | 135.33 | 8 | 1.618 / 63.4 | element 16 |
| 28 | -58.98 | 0.1 | air |  |
| 29 | 101.7 | 8 | 1.51112 / 60.5 | element 17 |
| 30 | -200.63 | 10 | air |  |
| 31 | -64.39 | 3 | 1.80518 / 25.4 | element 18 |
| 32 | -142.83 | 6.5 | 1.48749 / 70.2 | element 19 |
| 33 | -115.95 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 9 in text.md |
| f_3 | focal length | position 3 | 342 | mm | 1.37 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the third and the later values of a variable space on a line of their own, behind
  the index of the next glass or at the next surface. They were put back; three positions then have
  one image distance (within 0.25 mm). The focal lengths are not printed in the heading; 36 and 342
  follow from table 5 (f1/fT = 0.365, |f2/fT| = 0.0673) and from the numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
