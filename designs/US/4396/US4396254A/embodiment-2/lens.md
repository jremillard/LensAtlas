# Laser scanning lens, 7 elements, 247.7 mm

- lens: US4396254A/embodiment-2
- source: US4396254A
- example: Embodiment 2, in text.md
- type: laser scanning lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 247.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 1.064
- reading: program

## Description

A laser scanning lens by Nippon Kogaku K.K. from the patent "f.multidot..theta. Lens". It has 7
elements with spherical surfaces only. The focal length is 247.7 mm.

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
| 1 | -183.75849 | 4.7318 | 1.50853 / 70.1 | element 1 |
| 2 | 94.38621 | 7.5 | air |  |
| 3 | -483.85555 | 8.55299 | 1.56576 / 40.8 | element 2 |
| 4 | -91.36716 | 0.39469 | air |  |
| 5 | 97.885 | 27.81541 | 1.5358 / 53.6 | element 3 |
| 6 | 105 | 28 | air |  |
| 7 | -55.93444 | 20.58637 | 1.7739 / 25.4 | element 4 |
| 8 | -68.25397 | 2.6201 | air |  |
| 9 | 302.3298 | 34.79525 | 1.49132 / 82.3 | element 5 |
| 10 | -123.01617 | 0.39228 | air |  |
| 11 | -466.47533 | 3.09517 | 1.7739 / 25.4 | element 6 |
| 12 | 254.84433 | 11.26293 | air |  |
| 13 | 496.78675 | 19.74862 | 1.49136 / 82.3 | element 7 |
| 14 | -171.15637 | 325.56436 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 247.7 | mm | 0.991 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 325.564 | mm | 1.3 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
