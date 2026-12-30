# Two-lens objective with diffractive rings for blue-laser disc and DVD, 400 nm, 2.34 mm, NA 0.85

- lens: US6671247B1/example-12-blue
- source: US6671247B1
- example: Example 12 at 400 nm in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.34
- numerical_aperture: 0.85
- wavelength_um: 0.4
- reading: AI

## Description

A lens pair by Konica that reads blue-laser discs through a cover of 0.1 mm and DVDs through 0.6 mm.
Rings on the front face correct the spherical aberration that comes from the two wavelengths and
covers. Here with light of 400 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 400 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at 400 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.978.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5321 | 2.489 | 1.50767 | element 1, diffractive, asphere |
| 2 | 17.6737 | 1.106 | air | asphere |
| 3 | 1.1134 | 1.034 | 1.60039 | element 2, asphere |
| 4 | -199.389 | 0.2928 | air | asphere |
| 5 | infinity | 0.1 | 1.62158 | cover layer of the disc |
| 6 | infinity | 0.0015957 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.4218E-03 | -2.829E-03 | 4.8087E-04 | -9.631E-05 |
| 2 | 0 | 5.552E-02 | -3.2287E-02 | 6.4661E-03 | -3.4616E-04 |
| 3 | 0 | 6.6942E-02 | -1.1213E-01 | 6.2206E-02 | -7.6179E-02 |
| 4 | 0 | 1.226E-01 | -4.4575E-01 | 4.4697E-01 | 6.3971E-02 |

Diffractive terms, in mm of light path at 0.4 µm:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -0.0071549 | 0.00068588 | -0.00061172 | 0.00018122 | -2.0035E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.34 | mm | 0.00936 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rings (b2 to b10 in the patent, in mm) are designed for 400 nm. At 650 nm their light path is
  650/400 times larger, first order.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.010 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
