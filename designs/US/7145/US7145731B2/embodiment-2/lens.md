# Zoom lens, 4 elements, 7.333 to 14.014 mm

- lens: US7145731B2/embodiment-2
- source: US7145731B2
- example: Embodiment 2, tables 3 and 4 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.333 to 14.014
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nucam Corporation from the patent "Stepwise variable zoom lens system". It has 4
elements and 2 aspheric surfaces. The focal length is 7.333 to 14.014 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d3 | d4 | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 7.333 | 0.2 | 0.75 | 4.12 | 0.8 |
| 2 | 14.014 | 1.43 | 7.01 | 0.52 | 0.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.76 | 1.65 | 1.713 / 53.8 | element 1 |
| 2 | -10.797 | 0.6 | 1.805 / 25.4 | element 2 |
| 3 | 35.208 | d3 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | -4.789 | 1.9 | 1.53 / 55.9 | element 3, asphere |
| 6 | -2.557 | d6 | air | asphere |
| 7 | -6.451 | 1 | 1.847 / 23.8 | element 4 |
| 8 | infinity | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.1025E-02 | 1.1641E-02 | -7.69E-03 | -8.9E-04 |
| 6 | -10 | -5.9387E-02 | 1.753E-02 | -3.618E-03 | -2.33E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 0.8 | mm | 0.1 | printed | Embodiment 2, tables 3 and 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.8 | mm | 0.1 | printed | Embodiment 2, tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal lengths of the whole lens; the text speaks of a zoom ratio of about 2,
  the table gives 1.91.
- The table was read by an AI from the text of the patent and traced before it was taken.
