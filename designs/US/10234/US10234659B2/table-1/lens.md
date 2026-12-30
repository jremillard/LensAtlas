# Folded telephoto lens for a phone, 4 elements, 9 mm, f/2.4

- lens: US10234659B2/table-1
- source: US10234659B2
- example: Table 1, in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 9
- f_number: 2.4
- half_field_deg: 15.5
- wavelength_um: 0.5876
- reading: AI

## Description

A folded telephoto lens for a phone by Apple from the patent "Folded lens system with four
refractive lenses". It has 4 elements with 7 aspheric surfaces. The focal length is 9 mm at f/2.4,
with a half field of 15.5 degrees. A prism bends the light by 90 degrees between the first lens and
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

| position | focal length | F-number | half field (deg) | object distance | d13 |
|---|---|---|---|---|---|
| 1 | 9 | 2.4 | 15.5 | infinity | 0.1 |
| 2 | not given | 2.4 | 15.5 | 700 | 0.215 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4253 | air | stop |
| 2 | 4.139 | 0.709 | 1.513 / 56.6 | asphere |
| 3 | infinity | 2.0645 | 1.755 / 27.6 | plane plate |
| 4 | infinity | 2.0645 | 1.755 / 27.6 | plane plate |
| 5 | infinity | 0.1 | air |  |
| 6 | 6.218 | 0.798 | 1.651 / 21.5 | asphere |
| 7 | 2.68 | 1.481 | air | asphere |
| 8 | 3.33 | 1.5 | 1.545 / 55.9 | asphere |
| 9 | 6.486 | 0.952 | air | asphere |
| 10 | 3.586 | 0.908 | 1.545 / 55.9 | asphere |
| 11 | 2.701 | 1.075 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 | plane plate |
| 13 | infinity | d13 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.07535E-04 | 1.207931E-05 | 0 | 0 | 0 | 0 |
| 6 | 0 | -2.439694E-02 | 1.069533E-03 | 3.872791E-05 | 7.475811E-06 | -4.716422E-06 | 0 |
| 7 | 0 | -3.791761E-02 | 2.010331E-03 | -6.218673E-05 | -1.687762E-05 | -1.483912E-06 | 0 |
| 8 | 0 | -3.637417E-03 | -3.931192E-04 | -1.643827E-05 | -8.500108E-06 | 0 | 0 |
| 9 | 0 | -8.231862E-03 | 3.641826E-03 | -8.834411E-04 | 1.430153E-04 | -1.552517E-05 | 1.067392E-06 |
| 10 | 0 | -4.424514E-02 | 2.698281E-03 | 2.784513E-04 | -1.678942E-05 | 0 | 0 |
| 11 | 0 | -4.864336E-02 | 3.955844E-03 | -2.948393E-04 | 1.358085E-05 | 1.191172E-06 | -3.605321E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
