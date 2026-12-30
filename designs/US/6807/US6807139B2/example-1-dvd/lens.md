# Objective with diffractive rings for DVD and CD, DVD, 3.4 mm, NA 0.466

- lens: US6807139B2/example-1-dvd
- source: US6807139B2
- example: Example 1 with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.4
- magnification: -0.1470588235
- numerical_aperture: 0.466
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
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at 655 nm, first order. A negative C2 focuses.

## System

- Object at a distance of 25.82807 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.06853.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.38696 | 2.9 | 1.54094 | objective, diffractive, asphere |
| 2 | -5.0024 | 2.02682 | air | asphere |
| 3 | infinity | 0.6 | 1.57752 | cover layer of the disc |
| 4 | infinity | -0.0012626 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.4874 | -2.6458E-03 | 1.8535E-04 | -5.2811E-04 | 2.2666E-04 | -4.7529E-05 | 4.0351E-06 |
| 2 | -1.90222 | 2.23498E-02 | -1.11325E-02 | 5.18333E-03 | -1.48863E-03 | 2.17667E-04 | -1.25321E-05 |

Diffractive terms, in mm of light path at 0.655 µm:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -0.003438947 | -0.0007884235 | 1.525823E-05 | -1.644705E-05 | 2.758991E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.0136 | printed | table in text.md |
| magnification | magnification |  | -0.1470588235 | 1 | 0.000588 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has 2 zones. The table here has the inner one, which works for DVD and CD, up to 1.77653
  mm from the axis. The others are only for the DVD. Zone 2 (from 1.77653 mm): radius 2.43301,
  thickness 2.89186, K -0.8233, A4 0.011653, A6 -0.0070244, A8 0.0020291, A10 -0.0002815, A12
  1.536e-05, A14 -6.0691e-08; path of the rings in waves at 655 nm: C2 4.7541, C4 -3.8635, C6
  1.5428, C8 -0.31025, C10 0.021616.
- The text says that the terms of the rings are in radian, but only waves give a sharp focus. The
  rings are made for 720 nm. The table has them as light path at 655 nm, first order.
- Example 2 of the patent is the same lens but for the rings of the outer zone, so it is not a file
  of its own.
- Aperture: the numerical aperture at the object is the printed one at the disc, 0.466, times the
  magnification.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.018 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
