# Objective with diffractive rings for DVD and CD, CD, NA 0.49

- lens: US6781764B1/embodiment-1-cd
- source: US6781764B1
- example: Embodiment 1 with the CD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.4153
- numerical_aperture: 0.49
- wavelength_um: 0.78
- reading: AI

## Description

A plastic lens by Asahi (Pentax) that reads DVD and CD. Rings on the front face work as a weak
diffractive lens; they correct the spherical aberration that comes from the different thickness of
the cover layers. Here with the CD: cover layer 1.2 mm, light of 780 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 780 nm, as printed. The Abbe number is the one of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at 780 nm, first
  order. A negative C2 focuses.

## System

- Object at a distance of 60.6 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.4.
- Field: not given in the text.
- Image plane: the rear face of the cover layer. The last thickness is the distance to the paraxial
  focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.542 | 1.5 | 1.53677 / 55.6 | element 1, diffractive, asphere |
| 2 | -5.4 | 0.93 | air | asphere |
| 3 | infinity | 1.2 | 1.57346 | cover layer of the disc |
| 4 | infinity | 0.0010443 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.5 | -4.685E-03 | -1.687E-04 | -4.05E-04 | 8.06E-05 | -1.637E-04 |
| 2 | 0 | 4.036E-02 | -9.686E-03 | -4.85E-03 | 2.97E-03 | -4.92E-04 |

Diffractive terms, in mm of light path at 0.78 µm:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -0.00016848 | -0.0029796 | -0.0003042 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| working_distance | air space before the cover layer that puts the paraxial focus on its rear face |  | 0.93 | mm | 0.005 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table here has the inner one, up to 1.2 mm from the axis. The outer
  one has the radius 1.575, K -0.5, A4 0.002833, A6 -0.0008582, A8 4.16e-05, A10 -6.5e-05, A12
  -0.000147, P2 -1.156, P4 0.3532, P6 -0.22 (P are the terms of the path of the rings in waves).
  The patent text prints this A4 as 2.8330E-1, which would be almost a millimeter; E-3 is meant.
- The patent prints only nd 1.5436 and the Abbe number 55.7. The indices at the laser wavelengths,
  1.54044 at 660 nm and 1.53677 at 780 nm, are those of the same plastic in other patents of this
  company.
- The table has only the inner zone, so the aperture here is that of the inner zone.
- The index of the cover layer is not printed. Here it is that of polycarbonate, 1.57346, as printed
  in other patents of this company.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.001 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
