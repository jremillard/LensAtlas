# Eyepiece lens system, 4 elements, 10.002 mm

- lens: US5875057A/embodiment-2
- source: US5875057A
- example: Embodiment 2, Table 2 in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.002
- wavelength_um: 0.5876
- reading: AI

## Description

A eyepiece by Minolta Co., Ltd. from the patent "Eyepiece lens system". It has 4 elements and 2
aspheric surfaces. The focal length is 10.002 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is the usual conic constant. The patent prints 1 + K as epsilon.

## System

- Object at infinity.
- Stop: 11 in front of surface 1, as printed in the patent.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300 | 4.5 | 1.4914 / 57.8 | element 1 |
| 2 | -10.77 | 0.2 | air | asphere |
| 3 | -43 | 3.5 | 1.4914 / 57.8 | element 2 |
| 4 | -13 | 0.2 | air | asphere |
| 5 | 14 | 7.2 | 1.713 / 53.9 | element 3 |
| 6 | -12 | 1.5 | 1.84666 / 23.8 | element 4 |
| 7 | 24 | 3.158859 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 2 | -0.93 | -2.5E-07 |
| 4 | -0.55 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.002 | mm | 0.04 | printed | Embodiment 2, Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 10.052). The
  printed focal length is rounded.
- The table was read by an AI from the text of the patent and traced before it was taken.
