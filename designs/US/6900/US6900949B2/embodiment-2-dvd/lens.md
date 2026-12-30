# Collimator and objective for DVD and CD, DVD, NA 0.65

- lens: US6900949B2/embodiment-2-dvd
- source: US6900949B2
- example: Embodiment 2 with the DVD in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.8508
- magnification: -0.1456
- numerical_aperture: 0.53
- wavelength_um: 0.65
- reading: AI

## Description

Optics by Asahi (Pentax) that read DVD and CD. The light of the laser passes a collimator lens and a
glass plate (the beam combiner) and then the objective, which has an outer zone with rings for the
DVD only. With the DVD the light between collimator and objective is parallel. Here with the DVD:
cover layer 0.6 mm, light of 650 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The Abbe numbers are those of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at 650 nm, first
  order. A negative C2 focuses.

## System

- Object at a distance of 9.3 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.07717.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3 | 1.51452 / 64.2 | plate |
| 2 | infinity | 4 | air |  |
| 3 | 104 | 1.2 | 1.54082 / 55.7 | collimator |
| 4 | -9.4 | 5 | air | diffractive, asphere |
| 5 | 1.464 | 1.4 | 1.54082 / 55.7 | objective, asphere |
| 6 | -6 | 1.17 | air | asphere |
| 7 | infinity | 0.6 | 1.5803 / 29.9 | cover layer of the disc |
| 8 | infinity | -0.0020975 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -1.71E-03 | -4.67E-04 | -2.47E-04 | 0 | 0 |
| 5 | -0.5 | -6.49E-04 | 9.602E-04 | -8.344E-04 | 5.934E-04 | -2.938E-04 |
| 6 | 0 | 3.487E-02 | -5.65E-03 | -4.959E-03 | 2.5E-03 | -3.72E-04 |

Diffractive terms, in mm of light path at 0.65 µm:

| surface | C4 | C6 | C8 |
|---|---|---|---|
| 4 | 0.000975 | 0.00026 | 0.00013 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.1456 | 1 | 0.000582 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface numbers here start at the first surface after the laser.
- The table has only the inner zone of the objective (up to 1.3 mm from the axis). The outer zone
  has the front radius 1.497, K -0.5, A4 0.011767, A6 -0.003189, A8 0.000307, A10 -6.09E-05, A12
  -0.0001856, and rings with P2 -6.264, P4 9.48, P6 -3.41 (waves); it is used only with the DVD.
- The patent prints only nd and the Abbe numbers. The indices at 650 nm are those of the same
  materials: plastic 1.54082, polycarbonate 1.5803, BK7 1.51452.
- The aperture here is 0.53 at the disc, what the inner zone gives. The whole lens has 0.65.
- Misprint corrected: A6 of the last collimator surface is -4.6700E-04, the patent text has
  +4.6700E-04 (a lost minus sign). As printed, the wave error is 0.11 waves (CD) and 0.35 waves
  (DVD); with the minus sign it is below 0.005 waves with both discs.
- Surface 4 (the rear face of the collimator) has rings too; P4 1.5, P6 0.4, P8 0.2 in waves.
- Aperture: the numerical aperture at the object is the printed one at the disc, 0.53, times the
  magnification.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.001 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
