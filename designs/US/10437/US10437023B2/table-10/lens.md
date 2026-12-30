# Folded telephoto lens for a phone, 3 elements, 14 mm, f/3.3

- lens: US10437023B2/table-10
- source: US10437023B2
- example: Table 10, in text.md
- type: phone camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 14
- f_number: 3.3
- half_field_deg: 10.15
- wavelength_um: 0.5876
- reading: AI

## Description

A folded telephoto lens for a phone by Apple from the patent "Folded lens system with three
refractive lenses". It has 3 elements with 5 aspheric surfaces. The focal length is 14 mm at f/3.3,
with a half field of 10.15 degrees. A prism bends the light by 90 degrees between the first lens and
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

| position | focal length | F-number | half field (deg) | object distance | d12 |
|---|---|---|---|---|---|
| 1 | 14 | 3.3 | 10.15 | infinity | 0.1 |
| 2 | not given | 3.3 | 10.15 | 400 | 0.609 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 6.2947 | 0.6421 | 1.513 / 56.6 | asphere |
| 3 | -26.5633 | 0.1 | air |  |
| 4 | infinity | 2.4188 | 1.755 / 27.6 | plane plate |
| 5 | infinity | 2.4188 | 1.755 / 27.6 | plane plate |
| 6 | infinity | 0.4 | air |  |
| 7 | -4.3234 | 1.1 | 1.651 / 21.5 | asphere |
| 8 | -10 | 1.5007 | air | asphere |
| 9 | 2.932 | 1.31 | 1.545 / 55.9 | asphere |
| 10 | 3.0122 | 5.9174 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 | plane plate |
| 12 | infinity | d12 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.53594E-04 | -5.97512E-05 | 0 | 0 | 0 | 0 |
| 7 | 0 | 2.0574E-02 | -5.46667E-04 | -1.06822E-04 | 3.80956E-05 | -4.98149E-06 | 2.27653E-07 |
| 8 | 0 | 1.01611E-02 | 1.40041E-03 | -2.50611E-04 | 2.59255E-05 | 1.48356E-06 | -3.81073E-07 |
| 9 | 0 | -1.57282E-02 | 8.47553E-04 | -1.39986E-04 | 5.92396E-06 | -3.29881E-07 | -7.35242E-09 |
| 10 | 0 | -1.57571E-02 | 6.73362E-04 | -9.71331E-05 | 4.36111E-06 | -1.58201E-06 | 2.1651E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
