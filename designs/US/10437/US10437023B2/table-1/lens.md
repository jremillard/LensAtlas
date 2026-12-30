# Folded telephoto lens for a phone, 3 elements, 12 mm, f/2.6

- lens: US10437023B2/table-1
- source: US10437023B2
- example: Table 1, in text.md
- type: phone camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 12
- f_number: 2.6
- half_field_deg: 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A folded telephoto lens for a phone by Apple from the patent "Folded lens system with three
refractive lenses". It has 3 elements with 5 aspheric surfaces. The focal length is 12 mm at f/2.6,
with a half field of 11.75 degrees. A prism bends the light by 90 degrees between the first lens and
the others. The path is drawn straight here.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d11 |
|---|---|---|---|---|---|
| 1 | 12 | 2.6 | 11.75 | infinity | 0.1 |
| 2 | not given | 2.6 | 11.75 | 500 | 0.394 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.559 | air | stop |
| 2 | 4.79 | 0.791 | 1.513 / 56.6 | asphere |
| 3 | infinity | 2.503 | 1.755 / 27.6 | plane plate |
| 4 | infinity | 2.503 | 1.755 / 27.6 | plane plate |
| 5 | infinity | 0.4 | air |  |
| 6 | -12.618 | 1.1 | 1.651 / 21.5 | asphere |
| 7 | 15.437 | 2.0314 | air | asphere |
| 8 | 2.663 | 1.31 | 1.545 / 55.9 | asphere |
| 9 | 2.889 | 3.534 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 | plane plate |
| 11 | infinity | d11 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.32813E-04 | -1.18004E-05 | 0 | 0 | 0 | 0 |
| 6 | 0 | -6.25381E-03 | 1.7576E-03 | -2.52318E-04 | 3.09906E-05 | -3.51844E-06 | 1.71816E-07 |
| 7 | 0 | -1.16388E-02 | 3.1946E-03 | -5.75871E-04 | 1.13692E-04 | -1.70836E-05 | 1.13786E-06 |
| 8 | 0 | -1.5755E-02 | -5.84137E-04 | 4.73641E-05 | -4.04236E-05 | 7.61907E-06 | -8.24266E-07 |
| 9 | 0 | -1.08702E-02 | -1.17471E-03 | -7.75787E-05 | 8.08033E-05 | -1.85788E-05 | 1.31203E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12 | mm | 0.048 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
