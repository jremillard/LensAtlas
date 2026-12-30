# Endoscope objective, 6 elements, 1 mm

- lens: US4867546A/embodiment-3
- source: US4867546A
- example: Embodiment 3 in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- half_field_deg: 52.454
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endoscope". It has 6 elements and 2 aspheric surfaces. The focal length is 1 mm, with a half field
of 52.454 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 52.454 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.249 | 0.431 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.5336 | 0.7004 | air |  |
| 3 | infinity | 0.1616 | air | stop |
| 4 | -5.1135 | 0.9698 | 1.58913 / 61.11 | element 2 |
| 5 | -1.1946 | 0.1078 | air |  |
| 6 | 431.8244 | 0.9698 | 1.58913 / 61.11 | element 3 |
| 7 | -3.3672 | 0.1078 | air |  |
| 8 | 2.4551 | 1.6164 | 1.618 / 63.38 | element 4 |
| 9 | -1.6551 | 0.3664 | 1.84666 / 23.9 | element 5 |
| 10 | 10.706 | 0.3668 | air | asphere |
| 11 | 1.7661 | 1.0237 | 1.51633 / 64.15 | element 6 |
| 12 | infinity | -0.05893721 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 3.8819E-02 | -2.3129E-03 |
| 10 | 0 | 4.2299E-02 | -1.5892E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the patent prints n4 = 1.68100 for the glass of Abbe number 63.38. It is 1.61800, as
  in embodiment 9: the printed focal length then follows.
- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
