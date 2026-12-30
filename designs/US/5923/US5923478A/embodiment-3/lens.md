# Four-group video zoom with gradient glass, 4.5-25.7 mm f/1.85, embodiment 3

- lens: US5923478A/embodiment-3
- source: US5923478A
- example: Embodiment 3
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a video camera with a zoom ratio of nearly six. Three of its lenses are made of
glass whose index changes with the distance from the axis, so few lenses are needed. The plane plate
at the end stands for the filter. From Minolta.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876, 0.6563 and 0.4861 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d10 | d12 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.501 | 1.85 | 28.1 | 1.905 | 7.71 | 2.375 | 3.323 | 0.211024 |
| 2 | 12.112 | 2.14 | 11.05 | 7.017 | 3.087 | 1.146 | 4.32 | 0.21984 |
| 3 | 25.728 | 2.65 | 5 | 10.554 | 1.087 | 2.318 | 1.5 | 0.241554 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.865 | 4.49 | gradient 1 |  |
| 2 | -348.537 | d2 | air |  |
| 3 | -80.742 | 0.91 | gradient 2 | asphere |
| 4 | 6.011 | 1.48 | air | asphere |
| 5 | -3.26 | 1 | 1.84666/23.82 |  |
| 6 | -4.214 | d6 | air |  |
| 7 | 5.595 | 3.89 | 1.58913/61.11 | asphere |
| 8 | 11.316 | d8 | air |  |
| 9 | 7.106 | 3.16 | gradient 3 |  |
| 10 | -34.911 | d10 | air | asphere |
| 11 | infinity | 4.87 | 1.51680/64.20 |  |
| 12 | infinity | d12 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 6.1417925E-03 | -5.0444975E-04 | 6.8427535E-05 | -6.3175161E-06 | 2.837361E-07 |
| 4 | 0 | -6.9920243E-03 | 1.8619408E-04 | 2.9784475E-05 | -1.647341E-06 | 3.310959E-14 |
| 7 | 0 | -6.8187728E-04 | 5.4858446E-06 | -2.7204181E-06 | 1.9635593E-07 | -5.8699277E-09 |
| 10 | 0 | 1.4826166E-03 | 1.0926023E-04 | 2.0970038E-05 | -2.7455275E-06 | 1.7002255E-07 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.67 | -9.461345E-04 | -3.446368E-06 | -1.9855915E-08 | -5.3326538E-10 |
| 1 | 0.6563 | 1.66643 | -9.7309406E-04 | -4.397106E-06 | 6.4462676E-09 | -9.3441234E-10 |
| 1 | 0.4861 | 1.67817 | -8.8183116E-04 | -3.1269387E-06 | -7.4572542E-10 | -6.3602456E-10 |
| 2 | 0.5876 | 1.68893 | 5.0929027E-02 | 4.2375112E-03 | -4.6942128E-05 | 1.416726E-05 |
| 2 | 0.6563 | 1.6825 | 5.1203062E-02 | 4.3670081E-03 | -1.076263E-04 | 1.9782718E-05 |
| 2 | 0.4861 | 1.70461 | 4.9522319E-02 | 4.6718483E-03 | -1.2318123E-04 | 2.0098723E-05 |
| 3 | 0.5876 | 1.58913 | -4.4158993E-03 | -8.490145E-05 | -2.3960818E-05 | -4.2936106E-07 |
| 3 | 0.6563 | 1.58619 | -4.548444E-03 | -8.5163482E-05 | -2.4296569E-05 | -4.1112842E-07 |
| 3 | 0.4861 | 1.59583 | -4.14554239E-03 | -7.80744839E-05 | -2.3530474E-05 | -4.6871301E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.501 | mm | 0.018 | printed | heading of the table |
| f_2 | focal length | position 2 | 12.112 | mm | 0.0484 | printed | heading of the table |
| f_3 | focal length | position 3 | 25.728 | mm | 0.103 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N1 of the first gradient at 587.6 nm as -0.9961345e-3. With it the focal lengths
  come out up to 1.9 % too long, and the value does not lie between those for the C and F lines as
  it does in the other embodiments. With -0.9461345e-3 the focal lengths are right and the color
  error is in proportion, so this is taken for a misprint of one digit and corrected here.
- The table prints all aspheric terms of surface 3 with the exponent -2 (A6 -0.50444975e-2, A8
  0.68427535e-2, A10 -0.63175161e-2, A12 0.28373610e-2). With them the light from the axis is up to
  67 waves out of focus. With the exponents -3, -4, -5 and -6, as on the same surface in the other
  embodiments, it is below 0.07 waves at all three settings, so they are corrected here. For A12 the
  exponent -7 would do as well.
- The table was read by an AI from the text of the patent and traced before it was taken.
