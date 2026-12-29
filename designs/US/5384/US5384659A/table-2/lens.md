# Aspheric condenser lens of one element, 26.11 mm, NA 0.924

- lens: US5384659A/table-2
- source: US5384659A
- example: Table 2 (embodiment 1, example 2), in text.md
- type: condenser lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.11
- numerical_aperture: 0.924
- wavelength_um: 0.5461
- reading: AI

## Description

A very strong lens of one piece with two aspheric surfaces, by Mitsubishi. It collects the light of
an arc lamp into a parallel beam for a projector. The half angle of the cone is more than 65
degrees. The table runs from the parallel beam to the lamp. The glass has a high index.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 48.2513.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.08544 | 24.2 | 1.76168 / 27.5 | asphere |
| 2 | -949.05921 | 12.51 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.340219 | 1.78894E-07 | -1.97295E-08 | 3.17991E-11 | -2.88943E-14 |
| 2 | 1228.441377 | 9.14153E-06 | 1.09802E-08 | 1.75878E-11 | -3.5044E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.11 | mm | 0.02 | printed | Table 2 |
| bf | back focal length |  | 12.51 | mm | 0.03 | printed | Table 2, the last distance |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A test of the table: the printed focal length comes out exactly, and the whole wide cone meets
  within about 0.3 mm of the focus.
- The patent also prints WD = 9.32 mm, the free distance to the lamp. It is shorter than the last
  thickness, because the rim of the lens reaches further back than its middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
