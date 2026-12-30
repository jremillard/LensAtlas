# Wide-angle lens, 11 elements, 33.73 mm, f/1.44

- lens: US12235421B2/example-3
- source: US12235421B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.73
- f_number: 1.44
- half_field_deg: 32.68
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Canon from a patent on optical systems. It has 11 elements and 3 aspheric
surfaces. The focal length is 33.73 mm at f/1.44, with a half field of 32.68 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.68 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.638 | 2.26 | 1.58267 / 46.4 | element 1 |
| 2 | 27.122 | 9.3 | air |  |
| 3 | 52.499 | 11.03 | 2.001 / 29.1 | element 2 |
| 4 | -99.507 | 1.84 | 1.54072 / 47.2 | element 3 |
| 5 | 24.138 | 14.45 | air |  |
| 6 | -32.665 | 2 | 1.60342 / 38 | element 4 |
| 7 | 36.327 | 12 | 1.7725 / 49.6 | element 5 |
| 8 | -38.237 | 0.4 | air |  |
| 9 | 49.984 | 8.91 | 1.76802 / 49.2 | element 6, asphere |
| 10 | -74.122 | 0.4 | air | asphere |
| 11 | -97.086 | 2 | 1.85478 / 24.8 | element 7 |
| 12 | 102.731 | 9.99 | air |  |
| 13 | infinity | 18.16 | air |  |
| 14 | -29 | 2 | 1.69895 / 30.1 | element 8 |
| 15 | -85.904 | 0.27 | air |  |
| 16 | 427.013 | 6 | 1.804 / 46.6 | element 9 |
| 17 | -43.849 | 10.39 | air |  |
| 18 | -120.876 | 3 | 1.76802 / 49.2 | element 10, asphere |
| 19 | -86.309 | 0.5 | air |  |
| 20 | 48.129 | 9.02 | 1.497 / 81.5 | element 11 |
| 21 | -376.318 | 20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 6.46101E-07 | -1.56132E-09 | 4.53013E-12 |
| 10 | 0 | 1.93058E-06 | -2.70735E-09 | 7.75395E-12 |
| 18 | 0 | -3.87737E-06 | -1.96727E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.73 | mm | 0.135 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 20 | mm | 0.08 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
