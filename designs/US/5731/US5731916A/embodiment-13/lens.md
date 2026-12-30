# Endoscope relay lens with rod lenses, embodiment 13

- lens: US5731916A/embodiment-13
- source: US5731916A
- example: Embodiment 13 in text.md
- type: relay lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8840.8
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

## System

- Object at a distance of 4.5 from surface 1.
- Stop: 1 behind surface 3, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the last thickness is the calculated image.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.1159 | 13.8248 | 1.58913 / 60.97 | element 1 |
| 2 | -2.7561 | 10.9252 | 1.6398 / 34.48 | element 2 |
| 3 | -11.8028 | 2 | air |  |
| 4 | 11.8028 | 10.9252 | 1.6398 / 34.48 | element 3 |
| 5 | 2.7561 | 13.8248 | 1.58913 / 60.97 | element 4 |
| 6 | -9.1159 | 4.499854 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification -1 but not the distance of the object. It is calculated for
  equal distances in front and behind, about 4.5 mm: embodiment 14 puts such units 9 mm apart.
- Stop: the system is symmetrical; the pupil lies in the middle of the space between the two halves.
- Printed: F/6.55 and an image height of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
