# Zoom viewfinder with real image

- lens: US6141159A/example-9
- source: US6141159A
- example: Numerical Example 9 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder by Canon Kabushiki Kaisha from the patent "Viewfinder optical system". It has 6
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
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the pupil of the eye lies there.

| position | half field (deg) | entrance pupil diameter | d4 | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 31 | 2.91 | 2.39 | 7.52 | 1.35 |
| 2 |  | not given | 3.54 | 2.69 | 5.03 |
| 3 | 15 | 3.34 | 2.34 | 0.89 | 8.04 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.4 | 1.49171 / 57.4 | element 1, diffractive |
| 2 | infinity | 1.85 | air |  |
| 3 | infinity | 3 | 1.49171 / 57.4 | element 2, asphere |
| 4 | 19.626 | d4 | air |  |
| 5 | -4.322 | 1.3 | 1.49171 / 57.4 | element 3 |
| 6 | -21.358 | d6 | air |  |
| 7 | 11.599 | 2.8 | 1.49171 / 57.4 | element 4, asphere |
| 8 | -12.444 | 1.53 | air |  |
| 9 | infinity | 4.2 | 1.49171 / 57.4 | element 5, asphere |
| 10 | -7.964 | d10 | air |  |
| 11 | infinity | 14.5 | 1.5709 / 33.8 | prism |
| 12 | infinity | 1.5 | air |  |
| 13 | infinity | 24 | 1.5709 / 33.8 | prism |
| 14 | infinity | 0.2 | air |  |
| 15 | 27.633 | 2.5 | 1.49171 / 57.4 | element 6, asphere |
| 16 | -12.281 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 0.000786283 | -2.35476E-05 | 9.26607E-07 |
| 7 | 0 | -0.000123089 | -6.88633E-06 | 4.95196E-08 |
| 9 | 0 | -0.000815588 | -9.81455E-07 | 0 |
| 15 | 0 | -9.65364E-05 | -9.11764E-08 | 0 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 1 | 2.3007E-11 | 4.71032E-05 | 5.65911E-07 | -2.06028E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| power_1 | power, 1 / focal length | position 1 | 6.5781e-06 | 1/mm | 0.0002 | printed | Numerical Example 9 in text.md (f) |
| power_2 | power, 1 / focal length | position 2 | -0.00010013 | 1/mm | 0.0002 | printed | Numerical Example 9 in text.md (f) |
| power_3 | power, 1 / focal length | position 3 | -0.00017842 | 1/mm | 0.0002 | printed | Numerical Example 9 in text.md (f) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Entrance pupil: the patent prints the exit pupil, 8.8 to 4.8 mm in diameter. Multiplied by the
  calculated magnifications 0.331 and 0.696 this gives 2.91 and 3.34 mm.
- Calculated for an object at infinity: magnifications 0.331, 0.520, 0.696 in the positions 1 to 3;
  the light reaches the eye with -0.00 to 0.10 diopters. The picture is upside down in the
  calculation; the mirrors or prisms of the real finder turn it upright.
- The finder has a glass block for each prism, as the patent draws it. The patent prints the focal
  length of the whole finder, thousands of mm, because the light leaves nearly parallel.
- A finder with a diffractive surface against color fringes.
- The aberrations are drawn for an object 3 m away.
- The term r^4 of surface 3 (B) is printed as 7.86283.10 with the exponent lost. Used here: x 10^-4,
  as in the comparison example; the picture is then sharp at the edge too.
- The table was read by an AI from the text of the patent and traced before it was taken.
