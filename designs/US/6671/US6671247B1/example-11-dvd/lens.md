# Two-lens objective with diffractive rings for blue-laser disc and DVD, 650 nm, 2.42 mm, NA 0.65

- lens: US6671247B1/example-11-dvd
- source: US6671247B1
- example: Example 11 at 650 nm in text.md
- type: optical disc objective
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.42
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

- Object at a distance of 22.579 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.06669.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6851 | 2.477 | 1.49529 | element 1, diffractive, asphere |
| 2 | 18.3367 | 1.15 | air | asphere |
| 3 | 1.1229 | 1.124 | 1.58037 | element 2, asphere |
| 4 | 48.5371 | 0.201 | air | asphere |
| 5 | infinity | 0.6 | 1.57756 | cover layer of the disc |
| 6 | infinity | 0.0005839 | air |  |

Materials are the refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.2324E-03 | -2.7358E-03 | 4.9835E-04 | -9.2157E-05 |
| 2 | 0 | 6.0944E-02 | -3.198E-02 | 6.3385E-03 | -4.0811E-04 |
| 3 | 0 | 6.7309E-02 | -8.8713E-02 | 4.208E-02 | -3.8927E-02 |
| 4 | 0 | 9.9287E-02 | -2.0045E-01 | 1.994E-01 | 1.3539E-01 |

Diffractive terms, in mm of light path at 0.65 µm:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -0.01226534 | 0.001062002 | -0.0009628775 | 0.0003085388 | -4.022525E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.42 | mm | 0.00968 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rings (b2 to b10 in the patent, in mm) are designed for 400 nm. At 650 nm their light path is
  650/400 times larger, first order.
- The aperture here is 0.65 at the disc, what a DVD needs. The whole lens gives 0.88.
- Aperture: the numerical aperture at the object is the printed one at the disc, 0.65, times the
  magnification.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.005 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
