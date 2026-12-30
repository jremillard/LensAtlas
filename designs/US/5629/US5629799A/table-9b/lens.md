# Aspheric objective lens for optical discs, 3.29 mm, NA 0.55

- lens: US5629799A/table-9b
- source: US5629799A
- example: Table 9B in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.29
- wavelength_um: 0.633
- reading: AI

## Description

A lens by Asahi Optical that focuses laser light through the cover of an optical disc. It is the
plain lens that the patent compares with or adds a corrector to. The focal length is 3.29 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 633 nm, as the patent prints it. The Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.619.
- Half field: 0.85 degrees.
- Image plane: on the last surface.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.18 | 2.25 | 1.54151 / 55.6 | asphere |
| 2 | -6.25 | 1.332 | air | asphere |
| 3 | infinity | 1.2 | 1.58156 / 29.9 | disc |
| 4 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.3265 | -2.265E-03 | -5.014E-04 | -7.162E-06 | -3.194E-05 |
| 2 | 0 | 1.67E-02 | -5.08E-03 | 8E-04 | -4.848E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length of surfaces 1 to 2 |  | 3.29 | mm | 0.01316 | printed | Table 9B in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
