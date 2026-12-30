# Two-lens objective with diffractive rings for blue-laser disc and DVD, 650 nm, 1.98 mm, NA 0.65

- lens: US6671247B1/example-9-dvd
- source: US6671247B1
- example: Example 9 at 650 nm in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.98
- numerical_aperture: 0.65
- wavelength_um: 0.65
- reading: AI

## Description

A lens pair by Konica that reads blue-laser discs through a cover of 0.1 mm and DVDs through 0.6 mm.
Rings on the front face correct the spherical aberration that comes from the two wavelengths and
covers. Here with light of 650 nm.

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
- Entrance pupil diameter 2.574.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0363 | 2.5 | 1.49529 | element 1, diffractive, asphere |
| 2 | -14.8624 | 0.1 | air | asphere |
| 3 | 1.3492 | 1.35 | 1.58037 | element 2, asphere |
| 4 | -12.0423 | 0.2 | air |  |
| 5 | infinity | 0.6 | 1.57756 | cover layer of the disc |
| 6 | infinity | 0.0014052 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.1046E-02 | -4.1053E-03 | 9.8081E-04 | -6.7767E-04 |
| 2 | 0 | 3.027E-02 | -1.2017E-02 | -4.1606E-03 | 1.7831E-03 |
| 3 | 0 | -5.7028E-03 | 1.2791E-02 | -1.544E-02 | -7.1393E-03 |

Diffractive terms, in mm of light path at 0.65 µm:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | 0.0416325 | -0.003690862 | 0.001392479 | -0.0004017813 | -5.652887E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.98 | mm | 0.00792 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rings (b2 to b10 in the patent, in mm) are designed for 400 nm. At 650 nm their light path is
  650/400 times larger, first order.
- The aperture here is 0.65 at the disc, what a DVD needs. The whole lens gives 0.82.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.005 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
