# Four-group video zoom with gradient glass and grooves, 4.5-25.65 mm, example 2

- lens: US6384985B1/example-2
- source: US6384985B1
- example: Example 2
- type: zoom lens
- elements: 5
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

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 1.85 | 21.8 | 1.874 | 16.11 | 1.96 | 2.482 |
| 2 | 11.97 | 2.14 | 8.55 | 10.535 | 7.093 | 1.678 | 3.121 |
| 3 | 25.648 | 2.65 | 4 | 17.53 | 3.054 | 1.343 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.511 | 3 | 1.67000/57.07 |  |
| 2 | -133.741 | d2 | air | diffractive, asphere |
| 3 | -45.836 | 1.19 | gradient 1 | asphere |
| 4 | 7.259 | d4 | air | asphere |
| 5 | 1074.711 | 1.84 | 1.58913/61.11 | asphere |
| 6 | -6.345 | d6 | air |  |
| 7 | -5.713 | 1.99 | gradient 2 |  |
| 8 | -6.196 | d8 | air | asphere |
| 9 | infinity | 4.5 | 1.51633/64.15 |  |
| 10 | infinity | 3.052873 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.65939E-05 | -1.61807E-07 | -1.78798E-09 | 3.14265E-11 | 0 |
| 3 | 0 | 4.87689E-04 | 2.05231E-05 | 3.2297E-06 | -1.60004E-07 | 2.64528E-09 |
| 4 | 0 | -3.88569E-04 | 9.51283E-06 | 1.80463E-05 | -2.59983E-06 | 8.21291E-08 |
| 5 | 0 | -2.13988E-03 | 5.37121E-05 | -2.37078E-05 | 3.30489E-06 | -1.86163E-07 |
| 8 | 0 | 2.52423E-04 | -1.29516E-05 | -6.26213E-07 | -3.96109E-07 | 7.45911E-09 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.68893 | 6.22548E-03 | 3.09774E-05 | -3.04718E-06 | 2.54698E-06 |
| 1 | 0.6563 | 1.6825 | 6.28328E-03 | 1.66568E-04 | -1.81063E-05 | 2.96326E-06 |
| 1 | 0.4861 | 1.70461 | 5.89901E-03 | -2.7208E-05 | 4.71857E-06 | 2.30854E-06 |
| 2 | 0.5876 | 1.58913 | -1.46521E-02 | -2.77589E-04 | -2.64829E-06 | 1.52335E-06 |
| 2 | 0.6563 | 1.58619 | -1.46797E-02 | -3.02424E-04 | 4.99153E-10 | 1.45287E-06 |
| 2 | 0.4861 | 1.59583 | -1.44613E-02 | -2.77479E-04 | -5.10408E-06 | 1.76745E-06 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -8.0723E-04 | -8.43223E-06 | 1.16234E-07 | 1.06355E-09 | -2.15881E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.018 | printed | heading of the table |
| f_2 | focal length | position 2 | 11.97 | mm | 0.0479 | printed | heading of the table |
| f_3 | focal length | position 3 | 25.648 | mm | 0.103 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints R6 of the grooves on surface 2 as 0.116234e-5. With it the light from the axis is
  8 waves out of focus at the longest setting. With 0.116234e-6, near the values of the other
  examples, it is 0.03 waves, so this is taken for a misprint and corrected here.
- Stop: the text puts the aperture stop on the object side of the third lens unit, without a
  distance. So the front surface of that unit is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
