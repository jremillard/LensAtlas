# Folded telephoto lens for a phone, 4 elements, 8.1 mm, f/2.4

- lens: US10234659B2/table-18
- source: US10234659B2
- example: Table 18, in text.md
- type: phone camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.1
- f_number: 2.4
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: AI

## Description

A folded telephoto lens for a phone by Apple from the patent "Folded lens system with four
refractive lenses". It has 4 elements with 7 aspheric surfaces. The focal length is 8.1 mm at f/2.4,
with a half field of 15.6 degrees. A prism bends the light by 90 degrees between the first lens and
the others. The path is drawn straight here.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3656 | air | stop |
| 2 | 3.765 | 0.649 | 1.513 / 56.6 | asphere |
| 3 | infinity | 1.898 | 1.755 / 27.6 | plane plate |
| 4 | infinity | 1.898 | 1.755 / 27.6 | plane plate |
| 5 | infinity | 0.1 | air |  |
| 6 | 5.73 | 0.578 | 1.651 / 21.5 | asphere |
| 7 | 2.418 | 1.004 | air | asphere |
| 8 | 2.982 | 1.346 | 1.545 / 55.9 | asphere |
| 9 | 10.208 | 0.78 | air | asphere |
| 10 | 4.734 | 0.865 | 1.545 / 55.9 | asphere |
| 11 | 2.652 | 1.227 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 | plane plate |
| 13 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.36034E-04 | -2.111947E-05 | 0 | 0 | 0 | 0 |
| 6 | 0 | -3.40237E-02 | 3.386172E-03 | -7.735521E-06 | -1.696235E-05 | 0 | 0 |
| 7 | 0 | -5.016939E-02 | 4.162309E-03 | -2.891013E-04 | -1.413009E-05 | 0 | 0 |
| 8 | 0 | -1.819421E-03 | -9.935049E-04 | 3.70326E-05 | -1.09444E-05 | 0 | 0 |
| 9 | 0 | -7.779075E-03 | 4.046032E-03 | -1.280125E-03 | 2.265344E-04 | -3.220049E-05 | 3.230947E-06 |
| 10 | 0 | -6.462879E-02 | 3.617937E-03 | 4.038654E-04 | 1.039311E-05 | 0 | 0 |
| 11 | 0 | -6.507028E-02 | 6.851818E-03 | -4.452252E-04 | 5.908594E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.1 | mm | 0.0324 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
