# Zoom lens, 21 elements, 8.7535 to 125 mm

- lens: US5831771A/embodiment-1
- source: US5831771A
- example: First Embodiment in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.7535 to 125
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 21 elements and 2 aspheric
surfaces. The focal length is 8.7535 to 125 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d8 | d16 | d19 | d39 |
|---|---|---|---|---|---|
| 1 | 8.7535 | 0.83 | 47.65 | 5.03 | 2.0238 |
| 2 | 40 | 34.45 | 9.13 | 9.94 | 2.0238 |
| 3 | 125 | 45.55 | 3.5 | 4.46 | 2.0238 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -521.85 | 1.9 | 1.84666 / 23.82 | element 1 |
| 2 | 171.883 | 2.8 | air | asphere |
| 3 | 249.002 | 9.4 | 1.43388 / 95.57 | element 2 |
| 4 | -129.198 | 5.2 | air |  |
| 5 | 88.089 | 8.7 | 1.49782 / 82.52 | element 3 |
| 6 | -865.713 | 0.1 | air |  |
| 7 | 62.166 | 7.4 | 1.7481 / 52.3 | element 4 |
| 8 | 264.621 | d8 | air |  |
| 9 | 102.764 | 0.9 | 1.90265 / 35.72 | element 5 |
| 10 | 14.019 | 5.5 | air |  |
| 11 | -44.791 | 0.9 | 1.7481 / 52.3 | element 6, asphere |
| 12 | 36.904 | 0.1 | air |  |
| 13 | 23.008 | 6.2 | 1.6175 / 30.83 | element 7 |
| 14 | -13.647 | 0.9 | 1.80411 / 46.54 | element 8 |
| 15 | 125.945 | 2.4 | 1.86074 / 23.01 | element 9 |
| 16 | -122.5 | d16 | air |  |
| 17 | -24.915 | 0.9 | 1.7481 / 52.3 | element 10 |
| 18 | 54.347 | 2.7 | 1.86074 / 23.01 | element 11 |
| 19 | -400.129 | d19 | air |  |
| 20 | -68.073 | 3.6 | 1.4645 / 65.77 | element 12 |
| 21 | -27.589 | 0.1 | air |  |
| 22 | 52.987 | 5.4 | 1.48749 / 70.41 | element 13 |
| 23 | -88.727 | 0.1 | air |  |
| 24 | 65.278 | 7.1 | 1.50137 / 56.41 | element 14 |
| 25 | -39.536 | 1.2 | 1.86994 / 39.82 | element 15 |
| 26 | -175.382 | 36.3 | air |  |
| 27 | 45.758 | 6 | 1.4645 / 65.77 | element 16 |
| 28 | -56.878 | 0.7 | air |  |
| 29 | -71.071 | 1 | 1.86994 / 39.82 | element 17 |
| 30 | 32.743 | 7.3 | 1.48749 / 70.41 | element 18 |
| 31 | -42.526 | 0.1 | air |  |
| 32 | 157.576 | 5.4 | 1.53172 / 48.97 | element 19 |
| 33 | -29.546 | 1 | 1.86994 / 39.82 | element 20 |
| 34 | -130.985 | 0.1 | air |  |
| 35 | 29.193 | 4.4 | 1.48749 / 70.41 | element 21 |
| 36 | 396.495 | 10 | air |  |
| 37 | infinity | 30 | 1.60342 / 38.03 | prism block |
| 38 | infinity | 16.2 | 1.5168 / 64.1 | prism block |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 1.6949E-07 | -7.4565E-12 | 8.9183E-15 |
| 11 | 0 | 8.0949E-06 | -4.4929E-08 | 4.649E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 2.0238 | mm | 0.1 | printed | First Embodiment in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | First Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 2.0238 | mm | 0.1 | printed | First Embodiment in text.md |
| f_3 | focal length | position 3 | 125 | mm | 0.5 | printed | First Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 2.0238 | mm | 0.1 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length of position 1 is printed as 8.5; the table gives 8.75. The other two focal
  lengths and all three image distances fit, so the printed 8.5 is not used.
- The table was read by an AI from the text of the patent and traced before it was taken.
