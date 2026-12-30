# Zoom lens, 10 elements, 29.1 to 78.25 mm, f/3.24 to 7.73

- lens: US5175648A/example-2
- source: US5175648A
- example: Example 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.1 to 78.25
- f_number: 3.24 to 7.73
- half_field_deg: 36.62 to 15.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 29.1 to 78.25 mm at f/3.24 to 7.73, with a half field of 36.62 to
15.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 29.1 | 3.24 | 36.62 | 9.87 | 9.33 | 9.97 |
| 2 | 47.99 | not given | not given | 5.28 | 4.78 | 25.46 |
| 3 | 78.25 | 7.73 | 15.45 | 0.6 | 2.5 | 47.03 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.971 | 1 | 1.8044 / 40.9 | element 1 |
| 2 | 28.739 | 1 | air |  |
| 3 | 24.739 | 1.5 | 1.583 / 30 | element 2, asphere |
| 4 | 24.806 | 1.2 | air |  |
| 5 | 27.668 | 4 | 1.64769 / 33.8 | element 3 |
| 6 | -850.013 | d6 | air |  |
| 7 | 17.423 | 3 | 1.65844 / 50.9 | element 4 |
| 8 | 214.353 | 1.5 | air |  |
| 9 | -27.09 | 1.2 | 1.492 / 57 | element 5 |
| 10 | -54.139 | 0.6 | air | asphere |
| 11 | 177.605 | 1.2 | 1.78472 / 25.7 | element 6 |
| 12 | 22.837 | 6 | 1.51633 / 64.1 | element 7 |
| 13 | -16.001 | d13 | air |  |
| 14 | 62.802 | 3.5 | 1.60342 / 38 | element 8 |
| 15 | -21.661 | 0.5 | air |  |
| 16 | -29.531 | 1 | 1.7725 / 49.6 | element 9 |
| 17 | 1253.265 | 4.5 | air |  |
| 18 | -13.368 | 1 | 1.7725 / 49.6 | element 10 |
| 19 | 249.36 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0.689371 | -4.5584E-06 | -3.06883E-08 |
| 10 | -43.5404 | 6.762E-05 | 3.10836E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.1 | mm | 0.116 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.97 | mm | 0.07 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 47.99 | mm | 0.192 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.46 | mm | 0.07 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 78.25 | mm | 0.313 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 47.03 | mm | 0.07 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A_1 and A_2 are the terms of 4th and 6th order; K is the conic constant.
- The heading of the coefficients says "5th surface"; the asterisk in the lens table stands at
  surface 3, a plastic lens (index 1.583) like the other aspheric ones. The terms are used on
  surface 3, where the spherical aberration is small at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
