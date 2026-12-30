# Endoscope objective, 2 elements, 1 mm

- lens: US4867546A/embodiment-7
- source: US4867546A
- example: Embodiment 7 in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- half_field_deg: 40.751
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endoscope". It has 2 elements and 2 aspheric surfaces. The focal length is 1 mm, with a half field
of 40.751 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 40.751 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5725 | 1.51633 / 64.15 | asphere |
| 2 | infinity | 1.3991 | 1.8061 / 40.95 | element 1, stop |
| 3 | -1.2 | 0.5436 | air |  |
| 4 | 1.578 | 1.2126 | 1.8061 / 40.95 | element 2, asphere |
| 5 | infinity | -0.03403571 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.2374E-01 | 0 |
| 4 | 0 | -8.7329E-02 | -1.8044E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives f = 1.0040 instead of the printed 1; a digit of the table may be wrong.
- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
