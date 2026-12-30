# Zoom viewfinder, 0.41 to 0.93 times

- lens: US5978145A/embodiment-6
- source: US5978145A
- example: Embodiment 6 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom viewfinder by Minolta for a compact camera. Two of its plastic lenses carry fine diffractive
grooves, one in the objective and one on the eyepiece, which correct the colors. It shows the scene
0.41 to 0.93 times as large as the bare eye sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.07 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² in mm at the design wavelength of
  0.54607 um, first order. At another wavelength λ the path is φ λ / 0.54607 (λ in um). A negative
  C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | d2 | d4 |
|---|---|---|
| 1 | 12.12 | 0.78 |
| 2 | 1.87 | 9.34 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.382 | 1 | 1.58752 / 30.36 | element 1, asphere |
| 2 | 15.125 | d2 | air | asphere, diffractive |
| 3 | 10.815 | 2.8 | 1.49329 / 57.82 | element 2, asphere |
| 4 | -10.141 | d4 | air |  |
| 5 | 40 | 16 | 1.58752 / 30.35 | element 3 |
| 6 | infinity | 3 | air |  |
| 7 | 17.489 | 20 | 1.58752 / 30.36 | element 4 |
| 8 | infinity | 4.93 | air |  |
| 9 | 19.205 | 3 | 1.49329 / 57.82 | element 5, asphere |
| 10 | -21.24076 | 15 | air | diffractive |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -6.23E-04 | -2.04E-06 |
| 2 | 0 | -7E-04 | 2.8E-06 |
| 3 | 0 | -5.13E-04 | 1E-06 |
| 9 | 0 | -1.05E-04 | 2E-07 |

| surface | C2 |
|---|---|
| 2 | 0.001 |
| 10 | -0.0015 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 0.41 |  | 0.016 | printed | Embodiment 6 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 0.93 |  | 0.016 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.404, 0.916 in the positions 1 to 2; the
  light reaches the eye with -2.95 to -2.83 diopters. The picture is upside down in the calculation
  (minus sign); the prism of the real finder turns it upright.
- The prisms are drawn straight; the real light path is folded and turns the picture upright.
- The patent describes the grooves by the Sweatt model: a layer without thickness with the index
  10001 between two nearly equal radii. Here they are an ordinary diffractive surface with C2 =
  minus half the printed power of the grooves (-0.002 for surface 2, as the radii 15.12500 and
  15.1249540 show; the list prints it without the sign; +0.003 for surface 10).
- The patent prints r11 = 21.24076 and r12 = -21.2406234 for the two sides of the last layer. Both
  must be negative: with them the printed power of the eyepiece, 0.0505, follows. A minus sign was
  lost.
- The calculated magnifications are 1.5 percent smaller than the printed ones. The indices are for
  the e line (0.54607 um), the Abbe numbers as printed. The eye relief is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
