# Zoom lens, 6 elements, 1 to 3.45 mm

- lens: US7006300B2/embodiment-3
- source: US7006300B2
- example: Embodiment 3, tables 9 to 12 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 3.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fujinon Corporation from the patent "Three-group zoom lens". It has 6 elements and 4
aspheric surfaces. The focal length is 1 to 3.45 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d4 | d10 | d14 |
|---|---|---|---|---|
| 1 | 1 | 1.353 | 0.6 | 0.1494 |
| 2 | 3.45 | 0.044 | 2.965 | 0.1494 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.0105 | 0.1282 | 1.5084 / 56.4 | element 1, asphere |
| 2 | 0.7301 | 0.3554 | air | asphere |
| 3 | 1.1952 | 0.2 | 1.845 / 26.7 | element 2 |
| 4 | 1.7611 | d4 | air |  |
| 5 | infinity | 0.0233 | air | stop |
| 6 | 0.701 | 0.5308 | 1.5084 / 56.4 | element 3, asphere |
| 7 | -2.6552 | 0.0233 | air | asphere |
| 8 | 2.1641 | 0.3679 | 1.8221 / 44.2 | element 4 |
| 9 | -0.8567 | 0.2289 | 1.845 / 29.8 | element 5 |
| 10 | 0.7858 | d10 | air |  |
| 11 | 2.9886 | 0.3824 | 1.845 / 34 | element 6 |
| 12 | -3.555 | 0.2051 | air |  |
| 13 | infinity | 0.1026 | 1.5168 / 64.2 | plate |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.002612 | 1.111E-01 | -9.294E-02 | 4.544E-02 | 9.413E-05 |
| 2 | -0.6549 | 1.071E-01 | 4.717E-01 | -9.638E-01 | 9.812E-01 |
| 6 | -0.1609 | 5.526E-02 | 6.208E-01 | 1.867E+00 | 3.042E+00 |
| 7 | -0.002083 | 7.986E-01 | 1.26E+00 | 8.837E+00 | 2.521E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 3, tables 9 to 12 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.1494 | mm | 0.006 | printed | Embodiment 3, tables 9 to 12 in text.md |
| f_2 | focal length | position 2 | 3.45 | mm | 0.0138 | printed | Embodiment 3, tables 9 to 12 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.1494 | mm | 0.0207 | printed | Embodiment 3, tables 9 to 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to a focal length of 1 at the wide-angle end. The patent prints the ratio of
  the two focal lengths, 3.45.
- The table was read by an AI from the text of the patent and traced before it was taken.
