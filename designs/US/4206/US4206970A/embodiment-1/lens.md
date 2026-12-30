# Large lens for viewing a television screen, 3 elements, 610 mm

- lens: US4206970A/embodiment-1
- source: US4206970A
- example: Table in text.md
- type: loupe
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 610
- wavelength_um: 0.52
- reading: AI

## Description

A loupe by The United States of America as represented by the Administrator of the from the patent
"Chromatically corrected virtual image visual display". It has 3 elements with spherical surfaces
only. The focal length is 610 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 520 nm. The patent prints no Abbe numbers.
- The patent gives all lengths in cm. They are multiplied by 10 here.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1128.9 | 94.45 | 1.4936 | element 1 |
| 2 | -636.6 | 41.56 | air |  |
| 3 | 1814.3 | 38.1 | 1.5992 | element 2 |
| 4 | 370.3 | 26.66 | air |  |
| 5 | 470.4 | 162.47 | 1.4936 | element 3 |
| 6 | -589.3 | 474.0093 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 610 | mm | 2.44 | printed | Table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens makes a virtual picture of a television tube far away. The front of the tube lies 386 mm
  behind surface 6, inside the focal distance of the lens. Light is drawn from the eye to the tube,
  as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
