# Zoom lens, 6 elements, 28.84 to 77.6 mm

- lens: US6781769B2/embodiment-2
- source: US6781769B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 77.6
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Small-sized three-unit zoom lens". It has 6
elements and 5 aspheric surfaces. The focal length is 28.84 to 77.6 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 28.84 | not given | not given | 3.02 | 9.89 | 7.004995 |
| 2 | 52.9 | not given | not given | 4 | 4.19 | 28.529509 |
| 3 | 77.6 | not given | not given | 2.86 | 2 | 50.821229 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33 | 2 | 1.58423 / 30.49 | element 1, asphere |
| 2 | -30.313 | d2 | air |  |
| 3 | -15.65 | 2 | 1.58423 / 30.49 | element 2, asphere |
| 4 | -15.168 | 0.2 | air | asphere |
| 5 | -148.747 | 1.22 | 1.80518 / 25.42 | element 3 |
| 6 | 27.082 | 5 | 1.51742 / 52.43 | element 4 |
| 7 | -9.21 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -49.774 | 2.53 | 1.58423 / 30.49 | element 5, asphere |
| 10 | -30.155 | 4.18 | air | asphere |
| 11 | -9.1 | 1.5 | 1.741 / 52.64 | element 6 |
| 12 | -46.318 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.8161E-05 | 4.8846E-07 | -1.0393E-09 | 0 |
| 3 | 0 | -3.7729E-04 | -6.783E-06 | 4.2756E-07 | -5.2549E-09 |
| 4 | 0 | -6.2735E-05 | -8.4121E-07 | 2.6773E-07 | -1.3962E-09 |
| 9 | 0 | 1.0434E-04 | 2.286E-06 | -4.9528E-08 | 4.9207E-10 |
| 10 | 0 | -2.1368E-05 | 2.7244E-06 | -6.089E-08 | 4.3466E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 52.9 | mm | 0.212 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
