# Zoom lens, 10 elements, 1 to 9.5 mm, f/1.85 to 2.65

- lens: US5363242A/example-2
- source: US5363242A
- example: Example 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 9.5
- f_number: 1.85 to 2.65
- half_field_deg: 27 to 3.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 2 aspheric surfaces. The focal length is 1 to 9.5 mm at f/1.85 to 2.65, with a half
field of 27 to 3.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 27 | 0.2 | 3.34 | 1.23 | 1.137858 |
| 2 | 9.5 | 2.65 | 3.1 | 3.32 | 0.22 | 1.23 | 1.149182 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.874 | 0.1562 | 1.80518 / 25.4 | element 1 |
| 2 | 3.819 | 0.625 | 1.60311 / 60.7 | element 2 |
| 3 | -106.663 | 0.0521 | air |  |
| 4 | 3.567 | 0.4479 | 1.7725 / 49.6 | element 3 |
| 5 | 9.694 | d5 | air |  |
| 6 | 3.249 | 0.125 | 1.883 / 40.8 | element 4 |
| 7 | 0.918 | 0.5763 | air |  |
| 8 | -1.304 | 0.125 | 1.51742 / 52.4 | element 5 |
| 9 | 1.624 | 0.2917 | 1.84666 / 23.9 | element 6 |
| 10 | -41.068 | d10 | air |  |
| 11 | infinity | 0.2188 | air | stop |
| 12 | 3.348 | 0.5312 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -5.727 | d13 | air |  |
| 14 | 3.485 | 0.1458 | 1.84666 / 23.9 | element 8 |
| 15 | 1.44 | 0.0139 | air |  |
| 16 | 1.496 | 0.7812 | 1.58313 / 59.4 | element 9 |
| 17 | -2.804 | 0.8333 | air | asphere |
| 18 | infinity | 0.8333 | 1.51633 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -1.664E-02 | 1.065E-03 | -2.413E-03 |
| 17 | 0 | 1.917E-03 | -1.041E-03 | -9.156E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.08 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 9.5 | mm | 0.08 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints r2 = 3.189. It is read as 3.819, two digits exchanged: only then do the printed
  focal lengths 1 and 9.5 follow (with 3.189 they are 0.97 and 8.32) and the image stays in place
  between the two positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
