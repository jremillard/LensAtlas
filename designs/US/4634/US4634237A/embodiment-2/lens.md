# Zoom lens, 20 elements, 9.26 to 134 mm, f/1.6 to 2.2

- lens: US4634237A/embodiment-2
- source: US4634237A
- example: Second embodiment in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.26 to 134
- f_number: 1.6 to 2.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Zoom lens". It has 20 elements with spherical
surfaces only. The focal length is 9.26 to 134 mm at f/1.6 to 2.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d8 | d16 | d19 | d35 |
|---|---|---|---|---|---|---|
| 1 | 9.26 | 1.6 | 0.64 | 42.64 | 7.47 | 44.05531 |
| 2 | 35 | not given | 29.4 | 10.15 | 11.14 | 44.10012 |
| 3 | 134 | 2.2 | 42.7 | 3.13 | 4.83 | 44.62599 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -540.94 | 2.4 | 1.7847 / 26.07 | element 1 |
| 2 | 100.48 | 6.3 | air |  |
| 3 | 199.8 | 9.4 | 1.59319 / 67.87 | element 2 |
| 4 | -133.87 | 0.2 | air |  |
| 5 | 73.29 | 10.5 | 1.59319 / 67.87 | element 3 |
| 6 | -469.81 | 0.2 | air |  |
| 7 | 55.58 | 6.2 | 1.59319 / 67.87 | element 4 |
| 8 | 121.99 | d8 | air |  |
| 9 | 36.53 | 1 | 1.88069 / 41.02 | element 5 |
| 10 | 17.37 | 4.2 | air |  |
| 11 | -129.06 | 0.9 | 1.88069 / 41.02 | element 6 |
| 12 | 17.29 | 3.2 | 1.86074 / 23 | element 7 |
| 13 | 82.27 | 2.8 | air |  |
| 14 | -19.29 | 0.9 | 1.88069 / 41.02 | element 8 |
| 15 | 59.88 | 3 | 1.86074 / 23 | element 9 |
| 16 | -41.83 | d16 | air |  |
| 17 | -24.04 | 0.9 | 1.77279 / 49.44 | element 10 |
| 18 | 27.95 | 4 | 1.80518 / 25.36 | element 11 |
| 19 | -1642.96 | d19 | air |  |
| 20 | -127.31 | 5.3 | 1.5186 / 70.08 | element 12 |
| 21 | -27.04 | 0.2 | air |  |
| 22 | 217.27 | 4.1 | 1.5186 / 70.08 | element 13 |
| 23 | -63.27 | 0.2 | air |  |
| 24 | 46.58 | 7.3 | 1.49782 / 82.28 | element 14 |
| 25 | -76.47 | 1.3 | air |  |
| 26 | -52.1 | 1.5 | 1.88069 / 41.02 | element 15 |
| 27 | -3334.08 | 42.6 | air |  |
| 28 | 115.63 | 2 | 1.8858 / 41.26 | element 16 |
| 29 | 42.22 | 9.3 | 1.4645 / 65.79 | element 17 |
| 30 | -38.84 | 0.2 | air |  |
| 31 | 164.66 | 2 | 1.88069 / 41.02 | element 18 |
| 32 | 30.25 | 8.8 | 1.4645 / 65.79 | element 19 |
| 33 | -106.79 | 0.2 | air |  |
| 34 | 28.37 | 6.2 | 1.49782 / 82.28 | element 20 |
| 35 | 139.01 | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.26 | mm | 0.02 | printed | Second embodiment in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.02 | printed | Second embodiment in text.md |
| f_3 | focal length | position 3 | 134 | mm | 0.02 | printed | Second embodiment in text.md |
| f_g1 | focal length of surfaces 1 to 8 |  | 64.9 | mm | 0.004 | printed | f_1 of the second embodiment in text.md |
| f_g2 | focal length of surfaces 9 to 16 |  | -13.25 | mm | 0.004 | printed | f_2 of the second embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The head of the embodiment gives 9.22 to 134 mm, the table of the spaces 9.26. The calculated
  focal length is 9.26 at the short end and 131.6 at the long end, 1.8 percent less than printed;
  the image lies 0.57 mm further back there. The misfit is small and no misprint could be found.
- The table was read by an AI from the text of the patent and traced before it was taken.
