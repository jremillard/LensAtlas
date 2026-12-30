# Objective for a blue-laser optical disc, two elements, f 1.67 mm, NA 0.9

- lens: US6665130B2/example-6
- source: US6665130B2
- example: Example 6 in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.67
- numerical_aperture: 0.9
- wavelength_um: 0.405
- reading: AI

## Description

A tiny objective that focuses a blue laser on an optical disc, sharper than the Blu-ray lens with
its numerical aperture of 0.85. By Konica. Two elements: ground glass lenses with spherical faces,
coated with thin aspheric layers of plastic. The disc is covered by a layer of only 0.05 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 405 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 3.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.256 | 0.05 | 1.50686 / 57 | plastic layer on element 1, asphere |
| 2 | 2.4 | 1.95 | 1.799 / 49.6 | element 1 |
| 3 | 3.52 | 0.05 | 1.50686 / 57 | plastic layer on element 1 |
| 4 | 3.501 | 0.6 | air | asphere |
| 5 | 0.963 | 0.03 | 1.50686 / 57 | plastic layer on element 2, asphere |
| 6 | 1 | 1.1 | 1.799 / 49.6 | element 2 |
| 7 | infinity | 0.15 | air |  |
| 8 | infinity | 0.05 | 1.61949 / 30 | protective layer of the disc |
| 9 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.6013 | 8.3574E-03 | 5.3312E-03 | -2.6939E-03 | -2.5155E-04 | 3.6194E-04 | -1.0213E-04 | -1.8827E-06 |
| 4 | 5.0462 | 1.6481E-02 | -2.5899E-02 | -1.4303E-02 | 1.0762E-03 | -1.0143E-03 | 0 | 0 |
| 5 | -0.48853 | 1.6105E-01 | -4.9331E-01 | 8.1529E-01 | -6.6581E-01 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.67 | mm | 0.0051 | printed | Table 1 in text.md |
| image | paraxial image distance from the last surface |  | 0 | mm | 0.004 | printed | Table 7 in text.md: the picture lies on the rear face of the protective layer |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced with real rays up to the numerical aperture of 0.9: they cross the axis within 0.1 um of
  the rear face of the protective layer. This proves the table.
- The entrance pupil diameter is the printed D_IN, the width of the beam on surface 1 (2 NA f = 3.01
  mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
