# Two-lens objective with diffractive rings for blue-laser disc and DVD, 400 nm, 2.35 mm, NA 0.82

- lens: US6671247B1/example-10-blue
- source: US6671247B1
- example: Example 10 at 400 nm in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.35
- numerical_aperture: 0.82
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
- Diffractive surface: it adds the optical path φ(r) = C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at 400 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.92.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5445 | 3.121 | 1.50767 | element 1, diffractive, asphere |
| 2 | 30.1804 | 0.1 | air | asphere |
| 3 | 1.3476 | 1.222 | 1.60039 | element 2, asphere |
| 4 | 7.7991 | 0.478 | air | asphere |
| 5 | infinity | 0.1 | 1.62158 | cover layer of the disc |
| 6 | infinity | 0.0014599 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.0233E-04 | -4.0368E-03 | 9.8676E-04 | -1.7886E-04 |
| 2 | 0 | 8.4214E-02 | -5.8551E-02 | 1.4917E-02 | -1.3672E-03 |
| 3 | 0 | 2.8036E-02 | 3.5282E-02 | -6.4449E-02 | 1.3535E-02 |
| 4 | 0 | -4.7382E-02 | -6.3116E-02 | 1.5718E-01 | -6.6075E-02 |

Diffractive terms, in mm of light path at 0.4 µm:

| surface | C4 | C6 | C8 | C10 |
|---|---|---|---|---|
| 1 | -0.00081431 | -0.00035697 | 8.5236e-05 | -1.8259e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.35 | mm | 0.0094 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A4 of surface 3 is +2.8036E-2; the patent text has a minus sign. As printed
  the wave error is more than 1 wave with both discs; with this one change it is about 0.01 waves
  or less.
- The rings (b4 to b10 in the patent, in mm) are designed for 400 nm.
- The patent prints a numerical aperture of 0.85 (beam 4.0 mm wide). Rays more than 1.96 mm from
  the axis do not get through surface 3 as printed, so the beam here is 3.92 mm wide (numerical
  aperture 0.82).
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.011 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
