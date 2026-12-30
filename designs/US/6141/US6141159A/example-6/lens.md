# Viewfinder with real image

- lens: US6141159A/example-6
- source: US6141159A
- example: Numerical Example 6 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 27.8
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Viewfinder optical system". It has 4
elements and 4 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the d
  line (587.6 nm), first order. At another wavelength λ the path is φ λ / 587.6 nm. A negative C2
  focuses.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter 2.67.
- Half field: 27.8 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the pupil of the eye lies there.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.13 | 1.3 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 3.685 | 3.79 | air |  |
| 3 | infinity | 4 | air | stop |
| 4 | 11.209 | 3.7 | 1.49171 / 57.4 | element 2, asphere |
| 5 | -5.012 | 0.16 | air | asphere |
| 6 | infinity | 1 | 1.49171 / 57.4 | element 3, diffractive |
| 7 | infinity | 0.5 | air | diffractive |
| 8 | infinity | 13.69 | 1.5247 / 56.2 | prism |
| 9 | -20 | 1.5 | air |  |
| 10 | infinity | 24 | 1.5709 / 33.8 | prism |
| 11 | infinity | 0.8 | air |  |
| 12 | 27.633 | 2.35 | 1.49171 / 57.4 | element 4, asphere |
| 13 | -13.366 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -10.1637 | 0.0018906 | -0.000158334 | 1.15117E-05 |
| 4 | -0.354166 | 0.000120211 | -4.96249E-05 | 2.3396E-06 |
| 5 | -0.587434 | 0.000928063 | -2.70017E-05 | 2.21565E-06 |
| 12 | 0.10253 | -8.46894E-05 | -2.01808E-07 | 0 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 6 | -0.00373706 | 0.00018783 | -3.08445E-05 | -3.48661E-07 |
| 7 | 0.00016275 | 0.00011482 | 1.07176E-05 | 1.04286E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| power | power, 1 / focal length |  | -2.0446e-05 | 1/mm | 0.0002 | printed | Numerical Example 6 in text.md (f) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Entrance pupil: the patent prints the exit pupil, 8.0 mm in diameter. Multiplied by the calculated
  magnification 0.334 this gives 2.67 mm.
- Calculated for an object at infinity: magnification 0.334; the light reaches the eye with -0.01
  diopters. The picture is upside down in the calculation; the mirrors or prisms of the real finder
  turn it upright.
- The finder has a glass block for each prism, as the patent draws it. The patent prints the focal
  length of the whole finder, thousands of mm, because the light leaves nearly parallel.
- A finder with a diffractive surface against color fringes. Without that surface the light would
  not leave parallel.
- The table was read by an AI from the text of the patent and traced before it was taken.
