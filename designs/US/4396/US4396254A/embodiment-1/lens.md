# Laser scanning lens, 7 elements, 247.5 mm

- lens: US4396254A/embodiment-1
- source: US4396254A
- example: Embodiment 1, in text.md
- type: laser scanning lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 247.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 1.064
- reading: program

## Description

A laser scanning lens by Nippon Kogaku K.K. from the patent "f.multidot..theta. Lens". It has 7
elements with spherical surfaces only. The focal length is 247.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 1.064 um. The Abbe number is that of the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 90 in front of surface 1, as printed in the patent.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -212.4 | 4 | 1.51051 / 70 | element 1 |
| 2 | 100.42 | 7.5 | air |  |
| 3 | -1390 | 9 | 1.5662 / 40.8 | element 2 |
| 4 | -92.77 | 0.5 | air |  |
| 5 | 99.265 | 25 | 1.53546 / 53.6 | element 3 |
| 6 | 96.5 | 28 | air |  |
| 7 | -51.909 | 19.1 | 1.77442 / 25.5 | element 4 |
| 8 | -64.66 | 2.5 | air |  |
| 9 | 294.15 | 30 | 1.49339 / 81.9 | element 5 |
| 10 | -118.3 | 0.4 | air |  |
| 11 | -435.938 | 4 | 1.77442 / 25.5 | element 6 |
| 12 | 274.848 | 13.8 | air |  |
| 13 | 1411.027 | 25 | 1.49339 / 81.9 | element 7 |
| 14 | -155.43 | 304.409498 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 247.5 | mm | 0.99 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 304.4 | mm | 1.22 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
