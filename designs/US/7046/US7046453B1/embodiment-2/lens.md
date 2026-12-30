# Zoom lens, 6 elements, 5.056 to 8.932 mm

- lens: US7046453B1/embodiment-2
- source: US7046453B1
- example: Embodiment 2, tables 3 and 4 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.056 to 8.932
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nucam Corporation from the patent "Stepwise variable zoom lens system". It has 6
elements and 5 aspheric surfaces. The focal length is 5.056 to 8.932 mm. The table gives 2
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

| position | focal length | d2 | d9 | d13 |
|---|---|---|---|---|
| 1 | 5.056 | 5.639 | 2.44 | 0.5 |
| 2 | 8.932 | 2.759 | 5.32 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.995 | 0.6 | 1.543 / 56 | element 1, asphere |
| 2 | 3.857 | d2 | air | asphere |
| 3 | 2.499 | 1.135 | 1.803 / 46.4 | stop |
| 4 | -9.978 | 0.04 | 1.52 / 51.4 | element 3 |
| 5 | -9.978 | 0.466 | air | asphere |
| 6 | -6.501 | 0.6 | 1.847 / 23.8 | element 4 |
| 7 | 3.008 | 0.193 | air |  |
| 8 | 2.456 | 0.72 | 1.525 / 56.3 | element 5, asphere |
| 9 | 2.918 | d9 | air | asphere |
| 10 | 11.742 | 1.67 | 1.713 / 53.8 | element 6 |
| 11 | -11.742 | 0.698 | air |  |
| 12 | infinity | 0.3 | 1.517 / 64.2 | plate |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 8.998414 | -4.30239E-03 | 8.52077E-05 | 2.06663E-05 | -2.36851E-07 |
| 2 | -7.018141 | 8.44452E-03 | -1.32563E-03 | 8.41895E-05 | 1.47235E-05 |
| 5 | 3.549282 | 1.20077E-02 | -1.27473E-02 | 1.35419E-02 | -5.08264E-03 |
| 8 | -0.668731 | -3.1321E-02 | -2.24909E-02 | -5.04784E-03 | 2.64617E-03 |
| 9 | 2.530066 | -6.20857E-03 | -4.37533E-02 | 2.03316E-02 | -8.47188E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.1 | printed | Embodiment 2, tables 3 and 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.1 | printed | Embodiment 2, tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The patent prints no focal lengths of the whole lens, only their ratio z=1.771; the table gives
  1.767.
- The table was read by an AI from the text of the patent and traced before it was taken.
