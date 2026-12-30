# Camera lens, 5 elements, 13.83 mm, f/3.58

- lens: US12345857B2/example-4
- source: US12345857B2
- example: Example 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.83
- f_number: 3.58
- half_field_deg: 29.71
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon from a patent on optical systems. It has 5 elements and 6 aspheric surfaces.
The focal length is 13.83 mm at f/3.58, with a half field of 29.71 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.71 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.882 | 1.02 | 1.95375 / 32.3 | element 1 |
| 2 | 7.138 | 0.22 | 1.94594 / 18 | element 2 |
| 3 | 3.795 | 0.74 | air |  |
| 4 | infinity | 0.36 | air |  |
| 5 | 5.552 | 0.5 | 1.7645 / 49.1 | element 3, asphere |
| 6 | 8.765 | 3.27 | air | asphere |
| 7 | -4.324 | 1.31 | 1.5439 / 56 | element 4, asphere |
| 8 | -7.294 | 0.36 | air | asphere |
| 9 | 7.042 | 2.11 | 1.5439 / 56 | element 5, asphere |
| 10 | 11.987 | 4.92 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | 0 | 2.81554E-05 | 1.8485E-04 | -3.15509E-05 | 0 | 0 | 0 |
| 6 | 0 | 1.44367E-03 | 1.74832E-04 | -7.828E-06 | 0 | 0 | 0 |
| 7 | 0 | 7.70082E-03 | -1.14006E-03 | 1.49727E-04 | -1.18323E-05 | 4.67624E-07 | -3.71569E-10 |
| 8 | 0 | 4.07615E-03 | -5.26957E-04 | 7.96433E-05 | -6.17853E-06 | 2.3299E-07 | -3.35783E-09 |
| 9 | 0 | -5.14713E-03 | 3.05044E-04 | -1.15182E-05 | 2.36679E-07 | -2.1095E-09 | 0 |
| 10 | 0 | -3.9033E-03 | 1.84171E-04 | -6.54476E-06 | 1.46975E-07 | -1.40581E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.83 | mm | 0.0553 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.92 | mm | 0.02 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
