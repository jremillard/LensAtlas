# Objective with diffractive rings for DVD and CD, DVD, 3.36 mm, NA 0.548

- lens: US6781771B2/embodiment-1-dvd
- source: US6781771B2
- example: The embodiment with the DVD in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- numerical_aperture: 0.548
- wavelength_um: 0.65
- reading: AI

## Description

A plastic lens by Fuji Photo Optical that reads DVD and CD. Rings on the front face correct the
spherical aberration that comes from the different thickness of the cover layers. Here with the DVD:
cover layer 0.6 mm, light of 650 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 650 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at 650 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.682.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.04638 | 2.25 | 1.5059 | objective, diffractive, asphere |
| 2 | -6.23423 | 1.74 | air | asphere |
| 3 | infinity | 0.6 | 1.58 | cover layer of the disc |
| 4 | infinity | 0.0016866 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 5.3626562E-03 | -2.8123479E-04 | 8.6568343E-05 | -1.6751759E-05 |
| 2 | -1 | 1.8301403E-02 | -3.9580859E-03 | 3.4164515E-04 | -3.5660099E-06 |

Diffractive terms, in mm of light path at 0.65 µm:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | 0.0003559374 | -0.0007984576 | -0.0002534584 | 1.481663E-05 | 1.656127E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has two zones. The table has the inner one, for DVD and CD, up to 1.841 mm from the
  axis. The outer one, only for the DVD: the same numbers, but the surface lies 0.00392 mm further
  along the axis.
- The formula of the patent has K = 0 for a parabola. In the usual form this is K = -1, and the wave
  error proves it.
- The terms of the rings, W1 to W5, are printed in radian. The table has them as light path.
- The exponents of the last aspheric terms lost their minus sign in the text ("E5" is E-5, "E6" is
  E-6).
- The rings are made for 650 nm; the table has their light path at 650 nm, first order.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.007 waves
  (rms) at the best focus over the inner zone.
- The table was read by an AI from the text of the patent and traced before it was taken.
