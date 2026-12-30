# Eyepiece lens system, 4 elements, 9.999 mm

- lens: US5875057A/embodiment-3
- source: US5875057A
- example: Embodiment 3, Table 3 in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.999
- wavelength_um: 0.5876
- reading: AI

## Description

A eyepiece by Minolta Co., Ltd. from the patent "Eyepiece lens system". It has 4 elements and 1
aspheric surface. The focal length is 9.999 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is the usual conic constant. The patent prints 1 + K as epsilon.

## System

- Object at infinity.
- Stop: 9.2 in front of surface 1, as printed in the patent.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.5 | 4.5 | 1.5168 / 64.1 | element 1 |
| 2 | -14 | 0.2 | air |  |
| 3 | -40 | 3.5 | 1.4914 / 57.8 | element 2 |
| 4 | -10.69 | 0.2 | air | asphere |
| 5 | 14.5 | 7.5 | 1.62041 / 60.3 | element 3 |
| 6 | -11.3 | 1.5 | 1.84666 / 23.8 | element 4 |
| 7 | 97.97 | 2.923949 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 |
|---|---|---|
| 4 | -1.38 | -1.5E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.999 | mm | 0.04 | printed | Embodiment 3, Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- r1 is printed as 70.00. With it the focal length is 0.5 % and the printed power of the first lens
  (0.0427) 2 % off. 78.5 gives both and is used here; it is calculated, not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
