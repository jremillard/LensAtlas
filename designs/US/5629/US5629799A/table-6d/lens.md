# Aspheric glass objective lens for optical discs, 3.3 mm, NA 0.55

- lens: US5629799A/table-6d
- source: US5629799A
- example: Table 6D in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- wavelength_um: 0.78
- reading: AI

## Description

A lens by Asahi Optical that focuses laser light through the cover of an optical disc. It is the
plain lens that the patent compares with or adds a corrector to. The focal length is 3.3 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, as the patent prints it. The Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.63.
- Field: not given in the text.
- Image plane: on the last surface.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.206 | 2.145 | 1.58252 / 61.2 | asphere |
| 2 | -9.585 | 1.355 | air | asphere |
| 3 | infinity | 1.2 | 1.57346 | disc |
| 4 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.328 | -1.5E-03 | -1.67E-04 | -3.05E-05 | 8E-07 |
| 2 | 0 | 1.32E-02 | -2.52E-03 | 5.58E-04 | -5.34E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length of surfaces 1 to 2 |  | 3.3 | mm | 0.0132 | printed | Table 6D in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
