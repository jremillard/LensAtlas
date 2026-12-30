# Objective with diffractive rings for DVD and CD, DVD, 3.4 mm, NA 0.464

- lens: US6807139B2/example-3-dvd
- source: US6807139B2
- example: Example 3 with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.4
- magnification: -0.1388888889
- numerical_aperture: 0.464
- wavelength_um: 0.655
- reading: AI

## Description

A plastic lens by Konica that reads DVD and CD. The front face has zones with diffractive rings; the
inner zone is sharp with both discs, the outer zones only with the DVD. Here with the DVD: cover
layer 0.6 mm, light of 655 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 655 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm at 655
  nm, first order. A negative C2 focuses.

## System

- Object at a distance of 27.1651 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.06444.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.34223 | 2.9 | 1.54094 | objective, diffractive, asphere |
| 2 | -4.8416 | 2.01378 | air | asphere |
| 3 | infinity | 0.6 | 1.57752 | cover layer of the disc |
| 4 | infinity | 0.0003225 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.19842 | -7.8168E-03 | -2.6336E-03 | 6.5161E-04 | -4.6809E-04 | 1.3052E-04 | -1.7981E-05 |
| 2 | -16.3569 | 1.02626E-02 | -9.93228E-03 | 5.40235E-03 | -1.52935E-03 | 2.13329E-04 | -1.17997E-05 |

Diffractive terms, in mm of light path at 0.655 µm:

| surface | C4 | C6 | C8 | C10 |
|---|---|---|---|---|
| 1 | -0.000448544 | -0.0002271016 | 6.159489E-05 | -6.574235E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.0136 | printed | table in text.md |
| magnification | magnification |  | -0.1388888889 | 1 | 0.000556 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has 3 zones. The table here has the inner one, which works for DVD and CD, up to 1.757
  mm from the axis. The others are only for the DVD. Zone 2 (up to 1.952 mm): radius 2.45039,
  thickness 2.8929, K -0.75473, A4 0.013248, A6 -0.0075434, A8 0.0019491, A10 -0.00026331, A12
  1.8217e-05, A14 -5.1106e-07; path of the rings in waves at 655 nm: C2 8.3505, C4 -6.7131, C6
  1.4679, C8 -0.22767, C10 0.016721. Zone 3 (from 1.952 mm): radius 2.49115, thickness 2.8976, K
  -0.6719, A4 0.014186, A6 -0.0074834, A8 0.0019399, A10 -0.0002672, A12 1.7809e-05, A14
  -4.5775e-07; path of the rings in waves at 655 nm: C2 1.9429, C4 -4.1994, C6 1.43, C8 -0.26371,
  C10 0.017489.
- The text says that the terms of the rings are in radian, but only waves give a sharp focus. The
  rings are made for 720 nm. The table has them as light path at 655 nm, first order.
- Misprint corrected: the conic constant of the inner zone is +0.19842 (E-1), the patent text has
  +1.9842E-0. As printed the wave error is more than 100 waves, with E-1 it is 0.003 waves or less
  with both discs.
- Aperture: the numerical aperture at the object is the printed one at the disc, 0.464, times the
  magnification.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.004 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
