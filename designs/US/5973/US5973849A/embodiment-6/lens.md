# Three-group compact camera zoom with gradient glass, 38.9-133 mm, embodiment 6

- lens: US5973849A/embodiment-6
- source: US5973849A
- example: Embodiment 6
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: radial gradient index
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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d2 | d4 | d6 |
|---|---|---|---|---|---|
| 1 | 39 | 3.6 | 1 | 25.348 | 6.4785 |
| 2 | 75.3 | 5.84 | 17.32 | 14.551 | 31.8579 |
| 3 | 132.2 | 9.26 | 25.192 | 8.52 | 71.2357 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.763 | 4.546 | gradient 1 | asphere |
| 2 | 28.143 | d2 | air | asphere |
| 3 | -54.468 | 13 | gradient 2 | asphere |
| 4 | -14.545 | d4 | air | asphere |
| 5 | -20.519 | 1.107 | gradient 3 | asphere |
| 6 | 68.036 | d6 | air | asphere |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.4605E-05 | -3.877E-08 | -2.0976E-10 | -8.51E-13 | -5.6174E-15 |
| 2 | 0 | -1.2474E-05 | -4.6235E-08 | -4.0022E-10 | -3.2334E-12 | 1.4197E-14 |
| 3 | 0 | -7.2911E-05 | 9.4527E-08 | -9.2016E-09 | 1.7892E-10 | -9.252E-13 |
| 4 | 0 | 5.7695E-06 | -4.7917E-08 | -5.4778E-09 | 2.4387E-12 | 6.4533E-13 |
| 5 | 0 | 3.7359E-05 | -3.8061E-07 | 2.2097E-09 | 3.0354E-12 | -2.9399E-14 |
| 6 | 0 | -4.5821E-05 | -5.8353E-08 | 6.9408E-10 | -1.1103E-12 | -1.1518E-15 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | 7.262E-04 | 1.051E-06 | 5.086E-09 | 4.021E-12 |
| 1 | 0.6563 | 1.76781 | 7.165E-04 | 1.052E-06 | 4.65E-09 | 6.321E-12 |
| 1 | 0.4861 | 1.78333 | 7.445E-04 | 1.158E-06 | 3.999E-09 | 1.027E-11 |
| 2 | 0.5876 | 1.7725 | 6.576E-04 | 2.631E-06 | 2.049E-08 | 7.149E-10 |
| 2 | 0.6563 | 1.76781 | 6.48E-04 | 2.522E-06 | 2.382E-08 | 6.488E-10 |
| 2 | 0.4861 | 1.78333 | 6.839E-04 | 2.704E-06 | 2.269E-08 | 7.053E-10 |
| 3 | 0.5876 | 1.5168 | 6.578E-04 | 1.627E-07 | 5.33E-09 | -1.143E-13 |
| 3 | 0.6563 | 1.51432 | 6.92E-04 | -4.363E-07 | 9.11E-09 | -8.222E-12 |
| 3 | 0.4861 | 1.52237 | 5.508E-04 | 1.759E-06 | -3.256E-09 | 1.589E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | heading of the table |
| f_2 | focal length | position 2 | 75.3 | mm | 0.301 | printed | heading of the table |
| f_3 | focal length | position 3 | 132.2 | mm | 0.529 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
