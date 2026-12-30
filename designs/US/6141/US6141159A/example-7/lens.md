# Viewfinder with real image

- lens: US6141159A/example-7
- source: US6141159A
- example: Numerical Example 7 in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 27.8
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Canon Kabushiki Kaisha from the patent "Viewfinder optical system". It has 3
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
- Entrance pupil diameter 2.87.
- Half field: 27.8 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the pupil of the eye lies there.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.833 | 1.3 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 3.406 | 4 | air |  |
| 3 | infinity | 3.38 | air |  |
| 4 | 12.122 | 3.7 | 1.49171 / 57.4 | element 2, asphere |
| 5 | -4.687 | 1.74 | air | asphere |
| 6 | infinity | 13.69 | 1.5247 / 56.2 | prism |
| 7 | -20 | 1.5 | air | diffractive |
| 8 | infinity | 24 | 1.5709 / 33.8 | prism |
| 9 | infinity | 0.8 | air |  |
| 10 | 27.633 | 2.35 | 1.49171 / 57.4 | element 3, asphere |
| 11 | -13.366 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -11.2926 | 0.00207521 | -3.43894E-05 | 6.32235E-08 |
| 4 | -19.2334 | 0.000679073 | -1.29333E-05 | 1.71868E-06 |
| 5 | -0.767453 | 0.00105929 | -2.35408E-05 | 1.98857E-06 |
| 10 | 0.10253 | -8.46894E-05 | -2.01808E-07 | 0 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 7 | -0.0089393 | -3.49234E-05 | -5.18434E-08 | -9.97089E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| power | power, 1 / focal length |  | 0.00012671 | 1/mm | 0.0002 | printed | Numerical Example 7 in text.md (f) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Entrance pupil: the patent prints the exit pupil, 8.0 mm in diameter. Multiplied by the calculated
  magnification 0.359 this gives 2.87 mm.
- Stop: surface 3 is a plane without glass. In the examples with the same layout the patent calls
  this surface the fixed stop.
- Calculated for an object at infinity: magnification 0.359; the light reaches the eye with -0.05
  diopters. The picture is upside down in the calculation; the mirrors or prisms of the real finder
  turn it upright.
- The finder has a glass block for each prism, as the patent draws it. The patent prints the focal
  length of the whole finder, thousands of mm, because the light leaves nearly parallel.
- A finder with a diffractive surface against color fringes.
- The conic constants of surfaces 5 and 10 are printed as -7.67453 x 10^1 and 1.02530 x 10^1. Both
  lack the minus sign of the exponent: -0.767453 and 0.10253 (as in the other examples) give a sharp
  picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
