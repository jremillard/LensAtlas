# Three-group compact camera zoom with gradient glass, 38.9-133 mm, embodiment 11

- lens: US5973849A/embodiment-11
- source: US5973849A
- example: Embodiment 11
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A short zoom lens for a compact camera. The first two lenses are single lenses of a glass whose
index changes with the distance from the axis. This saves lenses that would otherwise be needed
against color errors. From Minolta.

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
- Field: image heights up to 21.6.
- Wavelengths: 0.5876, 0.6563 and 0.4861 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d2 | d4 |
|---|---|---|---|---|
| 1 | 38.9 | 3.6 | 2.65 | 22.803 |
| 2 | 75.5 | 5.7 | 14.641 | 12.148 |
| 3 | 133.2 | 9.25 | 22.015 | 6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.212 | 5 | gradient 1 | asphere |
| 2 | 28.745 | d2 | air | asphere |
| 3 | -46.593 | 10.382 | gradient 2 | asphere |
| 4 | -14.528 | d4 | air | asphere |
| 5 | -15.033 | 3.5 | 1.58340/30.23 | asphere |
| 6 | -14.233 | 1 | air | asphere |
| 7 | -15.245 | 1.5 | 1.61800/63.39 |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.7519E-06 | 4.9844E-09 | -1.2223E-10 | -7.9919E-13 | -1.635E-15 | 0 | 0 |
| 2 | 0 | -3.8682E-06 | -4.3815E-09 | -4.4936E-10 | -4.6616E-12 | 4.5077E-14 | 0 | 0 |
| 3 | 0 | -7.7517E-05 | 3.6765E-07 | -1.4696E-08 | 3.7847E-10 | -4.3081E-12 | 0 | 0 |
| 4 | 0 | -5.1638E-06 | -6.4961E-07 | 3.6638E-09 | 7.474E-11 | -2.1E-12 | 0 | 0 |
| 5 | 0 | 4.0782E-05 | 3.9978E-07 | 2.7107E-09 | -6.0168E-11 | -9.636E-14 | 3.4222E-15 | -8.2038E-18 |
| 6 | 0 | -6.6214E-06 | 4.0316E-07 | -2.4387E-09 | 9.1266E-12 | 2.3712E-13 | -4.3202E-15 | 1.1714E-17 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | 7.18186672E-04 | 2.07470146E-06 | 1.30296922E-08 | 6.50589854E-11 |
| 1 | 0.6563 | 1.76781 | 7.05113969E-04 | 2.08007202E-06 | 1.20262278E-08 | 6.90185707E-11 |
| 1 | 0.4861 | 1.78333 | 7.45042251E-04 | 2.24542917E-06 | 1.19021406E-08 | 7.5634635E-11 |
| 2 | 0.5876 | 1.7725 | 7.82786376E-04 | 3.92184349E-06 | 9.10172087E-08 | 4.12911689E-10 |
| 2 | 0.6563 | 1.76781 | 7.76034543E-04 | 3.56802537E-06 | 1.07657744E-07 | 7.88582416E-11 |
| 2 | 0.4861 | 1.78333 | 8.02618264E-04 | 4.09325429E-06 | 8.63083854E-08 | 6.34873935E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.005 | printed | heading of the table |
| f_2 | focal length | position 2 | 75.5 | mm | 0.005 | printed | heading of the table |
| f_3 | focal length | position 3 | 133.2 | mm | 0.005 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints A14 and A16 only twice below the columns of surfaces 4, 5 and 6. They belong to
  surfaces 5 and 6, as in the fourth embodiment, where every surface has a list of its own.
- The table prints the radius of surface 7 as -14.245. With it the focal lengths come out as 39.25,
  81.53 and 160.59 mm instead of 38.9, 75.5 and 133.2 mm. With -15.245 they are 38.80, 75.26 and
  132.66 mm and the light from the axis comes together, so this is taken for a misprint of one digit
  and corrected here.
- The table was read by an AI from the text of the patent and traced before it was taken.
