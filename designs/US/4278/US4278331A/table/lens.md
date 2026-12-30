# Zoom lens, 14 elements, 9.43 to 45.28 mm

- lens: US4278331A/table
- source: US4278331A
- example: the lens table in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 9.43 to 45.28
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Photographic objective which prevents
variation in angular field of view during focusing". It has 14 elements with spherical surfaces
only. The focal length is 9.43 to 45.28 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 19. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 3.58.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d7 | d12 | d16 | d29 |
|---|---|---|---|---|---|
| 1 | 9.43 | 4.60509 | 19.951 | 7.298 | 9.50094 |
| 2 | 45.28 | 23.1851 | 1.362 | 7.298 | 9.334818 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -132.964 | 1.2 | 1.80518 | element 1 |
| 2 | 47.729 | 7.98 | 1.56732 | element 2 |
| 3 | -125.086 | 1.96 | air |  |
| 4 | 71.508 | 6.29 | 1.6968 | element 3 |
| 5 | -114.888 | 0.2 | air |  |
| 6 | 34.212 | 5.4 | 1.6825 | element 4 |
| 7 | 81.805 | d7 | air |  |
| 8 | 363.049 | 0.9 | 1.6935 | element 5 |
| 9 | 12.195 | 2.61 | air |  |
| 10 | -16.671 | 0.9 | 1.6935 | element 6 |
| 11 | 13.785 | 2.79 | 1.8051 | element 7 |
| 12 | -7680.848 | d12 | air |  |
| 13 | 39.088 | 0.9 | 1.6476 | element 8 |
| 14 | 17.07 | 0.54 | air |  |
| 15 | 18.367 | 3.78 | 1.5163 | element 9 |
| 16 | -30.864 | d16 | air |  |
| 17 | infinity | 7.5 | 1.5163 | beam splitter or plate |
| 18 | infinity | 1.14 | air |  |
| 19 | infinity | 2.5 | air |  |
| 20 | 13.405 | 4.64 | 1.6667 | element 10 |
| 21 | 75.664 | 2.24 | air |  |
| 22 | -22.095 | 3 | 1.8051 | element 11 |
| 23 | 33.763 | 3.41 | air |  |
| 24 | 125.654 | 4.2 | 1.6667 | element 12 |
| 25 | -20.054 | 0.3 | air |  |
| 26 | 15.048 | 2.99 | 1.6584 | element 13 |
| 27 | -35.23 | 2.26 | air |  |
| 28 | -14.829 | 0.8 | 1.8051 | element 14 |
| 29 | -78.15 | d29 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.43 | mm | 0.0377 | printed | the lens table in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.50094 | mm | 0.05658 | printed | the lens table in text.md |
| f_2 | focal length | position 2 | 45.28 | mm | 0.181 | printed | the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aperture is not printed. The rays stay together up to about F/1.6.
- At 45.28 mm the image lies 0.17 mm closer to the lens than printed for 9.43 mm. A small misprint
  in the front part is likely. No single change removes it, so everything is kept as printed.
- Surface 19 is a plane surface without glass and is probably the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
