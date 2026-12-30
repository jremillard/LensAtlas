# Endoscope relay lens with rod lenses, embodiment 15

- lens: US5731916A/embodiment-15
- source: US5731916A
- example: Embodiment 15 in text.md
- type: relay lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -388.42
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens for a stiff endoscope by Olympus. Two thick rod lenses, each cemented to a thinner
lens, carry the picture on through the narrow tube at the same size. The two halves are mirror
images of each other.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4.5 from surface 1.
- Stop: 1 behind surface 3, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the last thickness is the calculated image.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.0088 | 17.2977 | 1.6398 / 34.48 | element 1, asphere |
| 2 | 5.5905 | 7.4523 | 1.57135 / 52.92 | element 2 |
| 3 | -10.6967 | 2 | air |  |
| 4 | 10.6967 | 7.4523 | 1.57135 / 52.92 | element 3 |
| 5 | -5.5905 | 17.2977 | 1.6398 / 34.48 | element 4 |
| 6 | -10.0088 | 4.500146 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | -5.5339E-04 |
| 6 | 0 | 5.5339E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification -1 but not the distance of the object. It is calculated for
  equal distances in front and behind, about 4.5 mm: embodiment 14 puts such units 9 mm apart.
- Stop: the system is symmetrical; the pupil lies in the middle of the space between the two halves.
- Printed: F/6.297 and an image height of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
