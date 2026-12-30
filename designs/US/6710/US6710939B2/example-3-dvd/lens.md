# Objective with diffractive rings for DVD and CD, DVD, 3.36 mm, NA 0.53

- lens: US6710939B2/example-3-dvd
- source: US6710939B2
- example: Example 3 with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- numerical_aperture: 0.53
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

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.58.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.107069 | 2.2 | 1.54094 | objective, diffractive, asphere |
| 2 | -8.379737 | 1.7485 | air | asphere |
| 3 | infinity | 0.6 | 1.57752 | cover layer of the disc |
| 4 | infinity | -0.000378 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.4825 | 2.5739E-02 | -3.2414E-03 | 4.2837E-04 | -3.3952E-05 | 0 | 0 |
| 2 | -14.701 | 1.9783E-02 | -1.2392E-02 | 5.4733E-03 | -1.4815E-03 | 2.099E-04 | -1.1917E-05 |

Diffractive terms, in mm of light path at 0.655 µm:

| surface | C4 | C6 | C8 | C10 |
|---|---|---|---|---|
| 1 | -0.001024879 | -0.0001330043 | 1.197405E-05 | -2.208529E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed numerical aperture with the DVD is 0.63. It needs the outer zone too; the inner zone
  of the table gives 0.53.
- Surface 1 has 3 zones. The table here has the inner one, which works for DVD and CD, up to 1.79 mm
  from the axis. The others are only for the DVD. Zone 2 (up to 1.9 mm): radius 2.06659, thickness
  2.18768, K -0.35921, A4 -0.0018478, A6 -0.0017288, A8 0.00012746, A10 -4.9017e-05; path of the
  rings in waves at 655 nm: C2 30.255, C4 -24.157, C6 8.6161, C8 -1.7355, C10 0.1256. Zone 3 (from
  1.9 mm): radius 2.1142, thickness 2.19879, K -0.32013, A4 -0.0038672, A6 -0.0010563, A8
  0.00029225, A10 -6.573e-05; path of the rings in waves at 655 nm: C2 15.661, C4 -21.835, C6
  8.9554, C8 -1.7327, C10 0.12618.
- The text says that the terms of the rings are in radian, but only waves give a sharp focus. The
  rings are made for 730 nm. The table has them as light path at 655 nm, first order.
- Example 4 of the patent is the same lens but for the second zone, so it is not a file of its own.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.001 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
