# Finder eyepiece with a prism, one element, 27.303 mm

- lens: US4926201A/embodiment-4
- source: US4926201A
- example: Embodiment 4 in text.md
- type: eyepiece
- elements: 1
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.303
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Minolta Camera Kabushiki Kaisha from the patent "Finder optical system". It has 1
elements and 1 aspheric surface. The focal length is 27.303 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses epsilon = 1 + K for the conic constant.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 40.64 | 1.8052 / 25.43 | plate |
| 2 | infinity | 1 | air |  |
| 3 | 29.153 | 2.3 | 1.4914 / 57.8 | element 1 |
| 4 | -24.209 | 26.59292 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | -4 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.303 | mm | 0.109 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table lists only the prism and the eyepiece lens; the patent numbers their surfaces 7 to 10.
  Light comes from the picture at the focus in front of the prism; here it is traced as printed,
  from surface 1 on, for light from infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
