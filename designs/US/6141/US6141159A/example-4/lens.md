# Viewfinder with real image

- lens: US6141159A/example-4
- source: US6141159A
- example: Numerical Example 4 in text.md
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
- Entrance pupil diameter 2.93.
- Half field: 27.8 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the pupil of the eye lies there.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.809 | 1.3 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 3.799 | 3.64 | air |  |
| 3 | infinity | 4 | air | stop |
| 4 | 12.51 | 3.7 | 1.49171 / 57.4 | element 2, asphere |
| 5 | -5.125 | 0.57 | air | asphere |
| 6 | infinity | 1 | 1.49171 / 57.4 | element 3 |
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
| 1 | -10.9315 | 0.00241117 | -0.000238385 | 1.57103E-05 |
| 4 | -9.90658 | 0.000148879 | -4.22557E-05 | 2.08627E-06 |
| 5 | -0.687681 | 0.000268812 | -2.11883E-05 | 1.10532E-06 |
| 12 | 0.10253 | -8.46894E-05 | -2.01808E-07 | 0 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 7 | -0.00408837 | 0.000271758 | -1.0863E-05 | 3.28603E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| power | power, 1 / focal length |  | -1.6065e-05 | 1/mm | 0.0002 | printed | Numerical Example 4 in text.md (f) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Entrance pupil: the patent prints the exit pupil, 8.0 mm in diameter. Multiplied by the calculated
  magnification 0.366 this gives 2.93 mm.
- Calculated for an object at infinity: magnification 0.366; the light reaches the eye with 0.00
  diopters. The picture is upside down in the calculation; the mirrors or prisms of the real finder
  turn it upright.
- The finder has a glass block for each prism, as the patent draws it. The patent prints the focal
  length of the whole finder, thousands of mm, because the light leaves nearly parallel.
- A finder with a diffractive surface against color fringes. Without that surface the light would
  not leave parallel.
- The table was read by an AI from the text of the patent and traced before it was taken.
