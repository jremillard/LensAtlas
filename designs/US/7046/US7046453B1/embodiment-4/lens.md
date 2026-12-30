# Zoom lens, 5 elements, 5.239 to 9.071 mm

- lens: US7046453B1/embodiment-4
- source: US7046453B1
- example: Embodiment 4, tables 7 and 8 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.239 to 9.071
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nucam Corporation from the patent "Stepwise variable zoom lens system". It has 5
elements and 4 aspheric surfaces. The focal length is 5.239 to 9.071 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d2 | d8 | d12 |
|---|---|---|---|---|
| 1 | 5.239 | 4.851 | 2.981 | 0.5 |
| 2 | 9.071 | 2.962 | 4.87 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.549 | 0.6 | 1.491 / 57.4 | element 1, asphere |
| 2 | 3.68 | d2 | air | asphere |
| 3 | 2.588 | 2.014 | 1.713 / 53.8 | stop |
| 4 | -5.913 | 0.412 | air |  |
| 5 | -2.721 | 0.6 | 1.805 / 25.4 | element 3 |
| 6 | 23.966 | 0.199 | air |  |
| 7 | 3.904 | 0.72 | 1.521 / 48.1 | element 4, asphere |
| 8 | 5.156 | d8 | air | asphere |
| 9 | 10.529 | 1.243 | 1.602 / 63.5 | element 5 |
| 10 | -625.866 | 0.6 | air |  |
| 11 | infinity | 0.3 | 1.517 / 64.2 | plate |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -6.651 | -1.776137E-02 | 2.587407E-03 | -1.600197E-04 | 2.851552E-06 |
| 2 | -7.7294 | -3.499917E-03 | 1.190527E-04 | 3.367767E-04 | -2.86085E-05 |
| 7 | -1 | -2.159358E-02 | -9.661138E-03 | -3.6002E-03 | 1.654988E-03 |
| 8 | 2.3876 | -3.432277E-05 | -1.3457811E-02 | 2.400977E-03 | 2.62352E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.1 | printed | Embodiment 4, tables 7 and 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.1 | printed | Embodiment 4, tables 7 and 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values** `bf_1` (calculated 2.29258), `bf_2` (calculated 5.05084): with the printed
  table the picture does not stay in place. A number of the first group seems to be wrong; no single
  change gives both the printed place and the printed ratio of the focal lengths.
- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The patent prints no focal lengths of the whole lens, only their ratio z=1.730; the table gives
  1.731.
- The table was read by an AI from the text of the patent and traced before it was taken.
