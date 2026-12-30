# Zoom lens, 11 elements, 1 to 12.5 mm, f/1.85 to 2.6

- lens: US5739961A/example-1
- source: US5739961A
- example: Example 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.5
- f_number: 1.85 to 2.6
- half_field_deg: 34.9 to 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 1 to 12.5 mm at f/1.85 to 2.6, with a half field of 34.9 to 3.2
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d17 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 34.9 | 0.17 | 4.44 | 2.11 | 1.026122 |
| 2 | 3.69 | not given | not given | 2.92 | 1.39 | 1.31 | 2.139513 |
| 3 | 12.5 | 2.6 | 3.2 | 4.75 | 0.26 | 1.8 | 0.9590353 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.449 | 0.26 | 1.84666 / 23.8 | element 1 |
| 2 | 6.09 | 0.28 | air |  |
| 3 | 9.215 | 0.83 | 1.6968 / 55.5 | element 2 |
| 4 | -64.894 | 0.04 | air |  |
| 5 | 4.815 | 0.96 | 1.6968 / 55.5 | element 3 |
| 6 | 51.436 | d6 | air |  |
| 7 | 15.137 | 0.17 | 1.7725 / 49.6 | element 4 |
| 8 | 1.407 | 0.63 | air |  |
| 9 | -4.105 | 0.15 | 1.72 / 50.3 | element 5 |
| 10 | 1.987 | 0.17 | air |  |
| 11 | 2.307 | 0.48 | 1.84666 / 23.8 | element 6 |
| 12 | 14.465 | d12 | air |  |
| 13 | infinity | 0.33 | air | stop |
| 14 | 6.786 | 0.65 | 1.58313 / 59.4 | element 7 |
| 15 | -3.034 | 0.11 | air |  |
| 16 | -2.251 | 0.22 | 1.60342 / 38 | element 8 |
| 17 | -3.452 | d17 | air |  |
| 18 | 3.16 | 0.17 | 1.84666 / 23.8 | element 9 |
| 19 | 1.761 | 0.74 | 1.51633 / 64.2 | element 10 |
| 20 | -6.35 | 0.04 | air |  |
| 21 | 51.743 | 0.41 | 1.48749 / 70.2 | element 11 |
| 22 | -6.787 | 1.09 | air |  |
| 23 | infinity | 1.09 | 1.51633 / 64.2 | filter or cover plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 3.69 | mm | 0.0148 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 12.5 | mm | 0.05 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to the focal length 1 at the wide end.
- Published a second time with the same numbers in US5754346A.
- Misprint: the text prints the index of surface 1 as 1.184666; The twin patent US5754346A prints
  the same example with 1.84666.
- Misprint: the text prints the index 1.15633 for surface 19, in the twin patent US5754346A too.
  With 1.51633, the number of the other examples, the three focal lengths follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
