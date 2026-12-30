# Zoom lens, 5 elements, 6.233 to 10.449 mm

- lens: US7046453B1/embodiment-3
- source: US7046453B1
- example: Embodiment 3, tables 5 and 6 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.233 to 10.449
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nucam Corporation from the patent "Stepwise variable zoom lens system". It has 5
elements and 4 aspheric surfaces. The focal length is 6.233 to 10.449 mm. The table gives 2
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
| 1 | 6.233 | 6.155 | 0.226 | 0.5 |
| 2 | 10.449 | 2.675 | 3.706 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.146 | 0.6 | 1.53 / 55.9 | element 1, asphere |
| 2 | 4.577 | d2 | air | asphere |
| 3 | 2.36 | 1.303 | 1.714 / 53.9 | stop |
| 4 | -25.167 | 0.269 | air |  |
| 5 | -18.123 | 0.6 | 1.806 / 25.5 | element 3 |
| 6 | 3.984 | 0.353 | air |  |
| 7 | 7.472 | 0.6 | 1.586 / 30.1 | element 4, asphere |
| 8 | 3.999 | d8 | air | asphere |
| 9 | infinity | 1.54 | 1.517 / 64.2 | element 5 |
| 10 | -6.65 | 3.195 | air |  |
| 11 | infinity | 0.3 | 1.517 / 64.2 | plate |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 10 | -2.65236E-03 | -4.14322E-05 | 4.44892E-05 | -3.57411E-06 | 1.04452E-07 |
| 2 | -17.93662 | 1.86584E-02 | -5.48912E-03 | 1.12657E-03 | -1.19483E-04 | 5.46056E-06 |
| 7 | 10 | -7.15584E-03 | -2.07769E-02 | 1.13479E-02 | -1.24601E-02 | 2.90921E-03 |
| 8 | -10 | -2.00784E-01 | -9.16909E-02 | 6.28447E-03 | -1.51789E-03 | 3.13116E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.1 | printed | Embodiment 3, tables 5 and 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.1 | printed | Embodiment 3, tables 5 and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- As printed the lens is not sharp: at f/4 light on the axis misses the focus by up to 3 mm at the
  first position. A12 of surfaces 7 and 8 are the very numbers of embodiment 1, and A4 and A6 of
  surface 8 are ten times larger than in the other embodiments, so the aspheric table is doubtful;
  no single change makes the lens sharp.
- The patent prints no focal lengths of the whole lens, only their ratio z=1.680; the table gives
  1.676.
- The table was read by an AI from the text of the patent and traced before it was taken.
