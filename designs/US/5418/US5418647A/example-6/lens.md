# Zoom lens, 6 elements, 36.03 to 68.45 mm, f/3.9 to 7.4

- lens: US5418647A/example-6
- source: US5418647A
- example: Example 6 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.03 to 68.45
- f_number: 3.9 to 7.4
- half_field_deg: 30 to 17.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens for use in a lens shutter
camera". It has 6 elements and 3 aspheric surfaces. The focal length is 36.03 to 68.45 mm at f/3.9
to 7.4, with a half field of 30 to 17.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 36.03 | 3.9 | 30 | 11.94 | 10.05514 |
| 2 | 49.73 | not given | not given | 7.73 | 22.49748 |
| 3 | 68.45 | 7.4 | 17.4 | 4.7 | 39.50869 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.14 | 1.5 | 1.583 / 30 | element 1, asphere |
| 2 | 30.109 | 2 | air |  |
| 3 | -12.451 | 1.5 | 1.583 / 30 | element 2, asphere |
| 4 | -13.136 | 3 | air |  |
| 5 | 42.264 | 0.8 | 1.62004 / 36.3 | element 3 |
| 6 | 16.188 | 3 | 1.48749 / 70.2 | element 4 |
| 7 | -13.42 | d7 | air |  |
| 8 | -40.381 | 2.86 | 1.583 / 30 | element 5, asphere |
| 9 | -22.74 | 4.46 | air |  |
| 10 | -9.897 | 1.2 | 1.713 / 53.9 | element 6 |
| 11 | -53.394 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.62371 | -1.158E-04 | -8.6652E-07 | 0 |
| 3 | 1.101 | 7.587E-05 | 8.438E-07 | 0 |
| 8 | 0 | 7.3028E-05 | 7.0097E-08 | 6.5497E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.03 | mm | 0.144 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 49.73 | mm | 0.199 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 68.45 | mm | 0.274 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm is behind the first lens group. It does not say how far.
- The term A6 of surface 3 is 0.84380E-6, the patent text has 0.84380E-5. With the printed number
  the lens is not sharp on the axis at any position. With 0.84380E-6 it is, and the other examples
  have terms of this size there.
- The table was read by an AI from the text of the patent and traced before it was taken.
