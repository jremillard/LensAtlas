# Zoom lens, 6 elements, 1 to 3.45 mm

- lens: US7006300B2/embodiment-1
- source: US7006300B2
- example: Embodiment 1, tables 1 to 4 in text.md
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
| 1 | 1 | 1.367 | 0.533 | 0.149 |
| 2 | 3.45 | 0.035 | 2.763 | 0.149 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.7436 | 0.1488 | 1.8083 / 46.9 | element 1 |
| 2 | 1.0067 | 0.4043 | air |  |
| 3 | 1.1541 | 0.1826 | 1.845 / 22.8 | element 2 |
| 4 | 1.4246 | d4 | air |  |
| 5 | infinity | 0.0233 | air | stop |
| 6 | 0.768 | 0.5226 | 1.5084 / 56.4 | element 3, asphere |
| 7 | -11.7732 | 0.0233 | air | asphere |
| 8 | 1.518 | 0.4144 | 1.842 / 43.8 | element 4 |
| 9 | -0.8656 | 0.265 | 1.8103 / 31 | element 5 |
| 10 | 0.7471 | d10 | air |  |
| 11 | 2.2452 | 0.3258 | 1.5084 / 56.4 | element 6, asphere |
| 12 | -1.9751 | 0.2051 | air | asphere |
| 13 | infinity | 0.1026 | 1.5168 / 64.2 | plate |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.161 | 1.934E-01 | -4.855E-01 | 8.441E+00 | -1.773E+01 |
| 7 | -0.00207 | 7.847E-01 | -1.026E+00 | 2.74E+01 | -5.797E+01 |
| 11 | -5.34e-05 | -3.222E-01 | 9.232E-01 | -1.141E+00 | 7.107E-01 |
| 12 | 7.36e-05 | -2.215E-01 | 7.558E-01 | -8.862E-01 | 5.572E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 1, tables 1 to 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.149 | mm | 0.006 | printed | Embodiment 1, tables 1 to 4 in text.md |
| f_2 | focal length | position 2 | 3.45 | mm | 0.0138 | printed | Embodiment 1, tables 1 to 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.149 | mm | 0.0207 | printed | Embodiment 1, tables 1 to 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to a focal length of 1 at the wide-angle end. The patent prints the ratio of
  the two focal lengths, 3.45.
- The table was read by an AI from the text of the patent and traced before it was taken.
