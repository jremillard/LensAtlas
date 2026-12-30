# Objective with diffractive rings for DVD and CD, DVD, 3.36 mm, NA 0.6

- lens: US6775064B2/embodiment-1-dvd
- source: US6775064B2
- example: Embodiment 1 with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- numerical_aperture: 0.6
- wavelength_um: 0.657
- reading: AI

## Description

A plastic lens by Asahi (Pentax) that reads DVD and CD. Rings on the front face work as a weak
diffractive lens; they correct the spherical aberration that comes from the different thickness of
the cover layers. Here with the DVD: cover layer 0.6 mm, light of 657 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 657 nm, as printed. The Abbe number is the one of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ in mm at 657 nm, first order. A
  negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.38.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.101 | 2.21 | 1.54059 / 55.6 | element 1, diffractive, asphere |
| 2 | -8.45 | 1.74 | air | asphere |
| 3 | infinity | 0.6 | 1.57982 | cover layer of the disc |
| 4 | infinity | -0.0002883 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.5 | -1.811E-03 | -2.449E-04 | -1.75E-05 | -3.514E-06 | -2.56E-06 |
| 2 | 0 | 1.602E-02 | -3.268E-03 | 1.299E-04 | 3.203E-05 | -3.745E-06 |

Diffractive terms, in mm of light path at 0.657 µm:

| surface | C4 | C6 |
|---|---|---|
| 1 | -0.001086021 | -9.88785E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table here has the inner one, up to 1.69 mm from the axis. The outer
  one has the radius 2.129, K -0.5, A4 -0.000672, A6 -1.462e-05, A8 -8.692e-05, A10 2.19e-05, A12
  -5.361e-06, P2 -2.56044, P4 -0.8, P6 -0.09 (P are the terms of the path of the rings in waves).
- The patent does not print the distance from the lens to the disc. It is calculated here, so that
  the paraxial focus lies on the back of the cover layer (0.6 mm for the DVD, 1.2 mm for the CD).
- The index of the cover layer is not printed. Here it is that of polycarbonate, 1.57982, as printed
  in other patents of this company.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.002 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
