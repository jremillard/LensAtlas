# Objective with diffractive rings for blue-laser disc and DVD, 405 nm, 3.05 mm, NA 0.66

- lens: US6807019B2/embodiment-1-blue
- source: US6807019B2
- example: Embodiment 1 at 405 nm in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.05
- numerical_aperture: 0.66
- wavelength_um: 0.405
- reading: AI

## Description

A plastic lens by Asahi (Pentax) that reads discs with blue-violet and with red light. Rings on the
front face are used in different diffraction orders: the third at 405 nm, the second for the longer
wavelength. Here with light of 405 nm and a cover layer of 0.6 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The Abbe numbers are those of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at 405 nm, third
  order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 4.026.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.007 | 1.8 | 1.56023 / 55.7 | element 1, diffractive, asphere |
| 2 | -11.628 | 1.64 | air | asphere |
| 3 | infinity | 0.6 | 1.62231 / 29.9 | cover layer of the disc |
| 4 | infinity | -0.0018881 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.5 | -1.42E-03 | -1.54E-04 | -6.5E-05 | 3.58E-05 | -1E-05 |
| 2 | 0 | 7.16E-03 | 1.74E-03 | -1.3E-03 | 2.51E-04 | -1.79E-05 |

Diffractive terms, in mm of light path at 0.405 µm:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -0.008505 | -0.00069255 | -0.00015066 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.05 | mm | 0.0122 | printed | table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints only nd (1.5436 and 1.5855) and the Abbe numbers. The indices at 405 nm, 1.56023
  for the lens and 1.62231 for the cover layer, are those printed for the same materials in other
  patents of this company.
- Check: with the paraxial focus behind the cover layer, the wave error on the axis is 0.011 waves
  (rms) at the best focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
