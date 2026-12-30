# DVD and CD objective, glass with a lacquer asphere, NA 0.5, 785 nm

- lens: US6928043B2/example-1-cd
- source: US6928043B2
- example: Paragraphs 26 to 31 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.787
- numerical_aperture: 0.5
- wavelength_um: 0.785
- reading: AI

## Description

A lens by Philips for DVD and CD. The body is a plain convex glass lens; a layer of lacquer only
0.022 mm thick gives it an aspheric face. This file is the CD at 785 nm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 785 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 2.78.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0716943 | 0.022 | 1.5589 | layer of lacquer, element 1, asphere |
| 2 | 2.32 | 1.9 | 1.7661 | element 2 |
| 3 | infinity | 0.955 | air |  |
| 4 | infinity | 1.2 | 1.5735 | cover layer of the disc |
| 5 | infinity | 0 | air | recorded layer |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | 5.1012159E-03 | -9.8850422E-04 | 6.0334583E-04 | -2.1740397E-04 | 1.9331367E-05 | 1.6587855E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 0 | mm | 0.02 | printed | Paragraphs 26 to 31 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the aspheric face as z = B2 r² + B4 r⁴ and so on. B2 is turned into a radius,
  1/(2 B2), with K = -1.
- The total thickness of 1.922 mm is read as lacquer and glass together: with it the focus lies on
  the disc within 0.001 mm.
- A flat plate of PMMA with steps stands in front of the lens. For DVD the steps are whole
  wavelengths and change nothing. For CD they correct the thicker disc and shift the focus a little.
  The plate is left out here.
- Without the plate the paraxial focus lies 0.0166 mm before the recorded layer, so the tolerance is
  0.02 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
