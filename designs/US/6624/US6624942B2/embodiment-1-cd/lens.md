# Objective with diffractive rings for DVD and CD, CD, inner zone

- lens: US6624942B2/embodiment-1-cd
- source: US6624942B2
- example: Embodiment 1 with the CD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- numerical_aperture: 0.457
- wavelength_um: 0.788
- reading: AI

## Description

A plastic lens by Asahi (Pentax) that reads DVD and CD. Rings on the front face work as a weak
diffractive lens; they correct the spherical aberration that comes from the different thickness of
the cover layers. Here with the CD: cover layer 1.2 mm, light of 788 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 788 nm, as printed. The Abbe number is the one of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at 788 nm, first
  order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.076.
- Field: not given in the text.
- Image plane: the rear face of the cover layer. The last thickness is the distance to the paraxial
  focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.131 | 2.2 | 1.53657 / 55.6 | element 1, diffractive, asphere |
| 2 | -8.185 | 1.387 | air | asphere |
| 3 | infinity | 1.2 | 1.57315 | cover layer of the disc |
| 4 | infinity | 0.0002547 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.5 | -2.07E-03 | -1.056E-04 | -1.323E-04 | 4.636E-05 | -1E-05 |
| 2 | 0 | 1.428E-02 | -2.043E-03 | -9.308E-05 | -1.647E-05 | 6.745E-06 |

Diffractive terms, in mm of light path at 0.788 µm:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -0.001182 | -0.00128444 | -0.00012608 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| working_distance | air space before the cover layer that puts the paraxial focus on its rear face |  | 1.387 | mm | 0.005 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table here has the inner one, up to 1.538 mm from the axis. The outer
  one has the radius 2.148, K -0.5, A4 -0.0009839, A6 8.702e-05, A8 -2.022e-05, A10 6.6044e-05, A12
  -1.1664e-05, P2 -3.03517, P4 -0.743, P6 -0.141 (P are the terms of the path of the rings in
  waves).
- The aperture here is that of the inner zone, 0.457 at the disc. The outer zone goes on to 2.023 mm.
- The index of the cover layer is not printed. Here it is that of polycarbonate, 1.57315, as printed
  in other patents of this company.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.009 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
