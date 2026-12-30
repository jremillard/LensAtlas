# Miniature camera lens, 3 elements

- lens: US8345359B1/example-1
- source: US8345359B1
- example: First specification, tables 1 and 2, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Hon Hai from the patent "Lens system". It has 3 elements, all with
aspheric faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.665 | 0.518 | 1.59 / 30 | element 1, asphere |
| 2 | 2.875 | 0.216 | air | asphere |
| 3 | infinity | 0.185 | air | stop |
| 4 | -3.095 | 1.274 | 1.55 / 55 | element 2, asphere |
| 5 | -0.597 | 0.051 | air | asphere |
| 6 | 1.671 | 0.372 | 1.59 / 30 | element 3, asphere |
| 7 | 0.606 | 0.546 | air | asphere |
| 8 | infinity | 0.61 | 1.517 / 64.167 | cover glass |
| 9 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.8794 | 9.388E-02 | 6.468E-02 | -3.279E-01 | 1.03631E+00 | -1.29737E+00 | 7.4675E-01 | 0 |
| 2 | 12.5287 | 3.4115E-01 | -7.7314E-01 | 2.32642E+00 | -4.50419E+00 | 5.11871E+00 | -6.30424E+00 | 0 |
| 4 | 7.7234 | -2.0554E-01 | -2.88745E+00 | 1.719915E+01 | -2.292991E+01 | -1.448691E+01 | -7.4E-04 | 0 |
| 5 | -0.8699 | 2.9495E-01 | -8.7881E-01 | 1.43884E+00 | -1.36889E+00 | 3.947E-02 | 6.0115E-01 | 0 |
| 6 | -7.7193 | -6.1534E-01 | 3.7065E-01 | -6.025E-02 | -2.87E-02 | 5.088E-02 | -3.027E-02 | 5.47E-03 |
| 7 | -3.8831 | -3.7384E-01 | 2.6114E-01 | -1.2224E-01 | 3.296E-02 | -5.08E-03 | 1.36E-03 | -3.5E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.05 | mm | 0.02 | printed | table 1 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length, F-number or field. The table gives a focal length of 1.910 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
