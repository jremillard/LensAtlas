# Four-group video zoom with gradient glass and grooves, 4.5-25.65 mm, example 4

- lens: US6384985B1/example-4
- source: US6384985B1
- example: Example 4
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a video camera with a zoom ratio of 5.7. It has lenses of glass whose index changes
with the distance from the axis, and one or two faces with fine grooves (diffractive surfaces) that
correct the color errors. The plane plate at the end stands for the filter. From Minolta.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for the d line (0.5876 um) in
  the first order.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876, 0.6563 and 0.4861 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d9 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 2 | 21.8 | 1.5 | 9.575 | 0.5 | 2.755 |
| 2 | 11.97 | 2.2 | 8.55 | 10.498 | 4.235 | 1.992 | 2.593 |
| 3 | 25.65 | 2.65 | 4 | 15.481 | 2.401 | 3.948 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.09 | 6 | 1.67000/57.07 |  |
| 2 | 88.091 | d2 | air | diffractive, asphere |
| 3 | 6.87 | 1.2 | gradient 1 | asphere |
| 4 | 2.68 | d4 | air | diffractive, asphere |
| 5 | -2.583 | 0.49 | 1.58913/61.11 | asphere |
| 6 | -2.654 | d6 | air |  |
| 7 | 6.49 | 0.68 | 1.84666/23.82 |  |
| 8 | 3.755 | 4 | 1.58913/61.11 |  |
| 9 | -4.813 | d9 | air | asphere |
| 10 | infinity | 4.5 | 1.51633/64.15 |  |
| 11 | infinity | 0.7938436 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 4.13135E-05 | -5.72308E-07 | 6.95463E-09 | -2.99451E-11 | 0 |
| 3 | 0 | -3.06554E-03 | 2.05407E-04 | -1.3602E-05 | 3.11147E-07 | 1.7346E-09 |
| 4 | 0 | -9.66688E-03 | -4.03297E-05 | -3.6863E-05 | -9.95262E-06 | 0 |
| 5 | 0 | -2.53535E-03 | 2.51267E-05 | -4.56775E-04 | 1.69697E-04 | -2.58558E-05 |
| 9 | 0 | 1.5112E-03 | 8.8736E-05 | -2.06285E-05 | 2.53984E-06 | -1.18868E-07 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.68893 | 2.449E-03 | 2.5E-06 | 1.8E-07 | 6E-09 |
| 1 | 0.6563 | 1.6825 | 2.4E-03 | 1.8E-06 | 1.28E-07 | 8E-09 |
| 1 | 0.4861 | 1.70461 | 2.489E-03 | 3.6E-06 | 2.4E-07 | 4E-09 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -1.16134E-03 | -1.13046E-05 | 3.69518E-07 | -4.68896E-09 | 2.04026E-11 |
| 4 | 5.14458E-03 | 1.54266E-05 | -3.3158E-04 | 7.09356E-05 | -9.06991E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.018 | printed | heading of the table |
| f_2 | focal length | position 2 | 11.97 | mm | 0.0479 | printed | heading of the table |
| f_3 | focal length | position 3 | 25.65 | mm | 0.103 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness 4.50 of the last plate is printed one line too low, beside surface 11.
- Stop: the text puts the aperture stop on the object side of the third lens unit, without a
  distance. So the front surface of that unit is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
