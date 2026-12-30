# Zoom lens, 7 elements, 39.1 to 77 mm, f/3.9 to 7.7

- lens: US5617253A/example-1
- source: US5617253A
- example: Example 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.1 to 77
- f_number: 3.9 to 7.7
- half_field_deg: 29 to 15.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, LTD. from the patent "Zoom lens". It has 7 elements and
2 aspheric surfaces. The focal length is 39.1 to 77 mm at f/3.9 to 7.7, with a half field of 29 to
15.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 |
|---|---|---|---|---|---|
| 1 | 39.1 | 3.9 | 29 | 11.628 | 9.5 |
| 2 | 77 | 7.7 | 15.7 | 3 | 45 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.204 | 2.55 | 1.58913 / 61.3 | element 1 |
| 2 | 40.4 | 1.21 | air |  |
| 3 | -18.2 | 5.5 | 1.744 / 44.9 | element 2 |
| 4 | 16.59 | 3.05 | 1.5168 / 64.2 | element 3 |
| 5 | -16.59 | 1.16 | air |  |
| 6 | 29.8 | 2.83 | 1.5168 / 64.2 | element 4 |
| 7 | -29.8 | d7 | air |  |
| 8 | -30.69 | 2.86 | 1.59044 / 30.9 | element 5 |
| 9 | -14.216 | 1.31 | air | asphere |
| 10 | -25.16 | 1 | 1.49176 / 57.4 | element 6, asphere |
| 11 | 102.5 | 4.59 | air |  |
| 12 | -11.6 | 1.8 | 1.744 / 44.9 | element 7 |
| 13 | -31.1 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | -7.4925287967 | -1.501185854631E-04 | 9.956860394996E-07 | -5.11653134843E-09 |
| 10 | -30.0396279671 | -8.163472875418E-06 | 3.327562245679E-07 | -1.083694004586E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.5 | mm | 0.2346 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 77 | mm | 0.308 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 45 | mm | 0.462 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The K of the patent is the usual conic constant.
- The stop stands in the variable space between the groups. The patent prints no distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
