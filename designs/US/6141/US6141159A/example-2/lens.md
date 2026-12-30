# Viewfinder with real image

- lens: US6141159A/example-2
- source: US6141159A
- example: Numerical Example 2 in text.md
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
elements and 3 aspheric surfaces.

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
- Entrance pupil diameter 1.64.
- Half field: 27.8 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the pupil of the eye lies there.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.689 | 1.3 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 2.941 | 4.7 | air |  |
| 3 | infinity | 3.17 | air | stop |
| 4 | 9.886 | 3.7 | 1.49171 / 57.4 | element 2, asphere |
| 5 | -4.129 | 0.17 | air | diffractive |
| 6 | infinity | 13.69 | 1.5247 / 56.2 | prism |
| 7 | -20 | 1.5 | air |  |
| 8 | infinity | 24 | 1.5709 / 33.8 | prism |
| 9 | infinity | 0.81 | air |  |
| 10 | 27.633 | 2.35 | 1.49171 / 57.4 | element 3, asphere |
| 11 | -13.366 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -52.6499 | 0.00151439 | -1.59974E-05 | 2.16369E-06 |
| 4 | -26.7765 | 0.00129504 | 0.000163472 | -4.72881E-05 |
| 10 | 0.10253 | -8.46894E-05 | -2.01808E-07 | 0 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 5 | -0.00521488 | 0.000755564 | -6.1414E-05 | -8.33074E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| power | power, 1 / focal length |  | 0.00023962 | 1/mm | 0.0002 | printed | Numerical Example 2 in text.md (f) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Entrance pupil: the patent prints the exit pupil, 8.0 mm in diameter. Multiplied by the calculated
  magnification 0.205 this gives 1.64 mm.
- Calculated for an object at infinity: magnification 0.205; the light reaches the eye with -0.07
  diopters. The picture is upside down in the calculation; the mirrors or prisms of the real finder
  turn it upright.
- The finder has a glass block for each prism, as the patent draws it. The patent prints the focal
  length of the whole finder, thousands of mm, because the light leaves nearly parallel.
- A finder with a diffractive surface against color fringes. Without that surface the light would
  not leave parallel.
- The table was read by an AI from the text of the patent and traced before it was taken.
