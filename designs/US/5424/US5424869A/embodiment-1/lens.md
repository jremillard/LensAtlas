# Zoom lens, 10 elements, 5.3 to 30.8 mm

- lens: US5424869A/embodiment-1
- source: US5424869A
- example: Tables 1, 2 and 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.3 to 30.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 5.3 to 30.8 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d10 | d12 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.3 | not given | 1 | 16.52 | 2.57 | 3.519 | 3 |
| 2 | 15.47 | not given | 10.5 | 7.02 | 1.207 | 4.882 | 3 |
| 3 | 30.8 | not given | 14.92 | 2.6 | 2.946 | 3.143 | 3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.36 | 1 | 1.71736 / 29.5 | element 1 |
| 2 | 14.94 | 5.76 | 1.51823 / 59 | element 2 |
| 3 | 248.6 | 0.25 | air |  |
| 4 | 15.27 | 4.26 | 1.492 / 56 | element 3 |
| 5 | 81.18 | d5 | air |  |
| 6 | 94.84 | 1.3 | 1.492 / 56 | element 4 |
| 7 | 4.05 | 3.17 | air | asphere |
| 8 | -11.76 | 0.7 | 1.6727 / 32.2 | element 5 |
| 9 | 5.8 | 2.37 | 1.84666 / 23.8 | element 6 |
| 10 | -143.6 | d10 | air |  |
| 11 | 8.98 | 2.26 | 1.492 / 56 | element 7 |
| 12 | -31.65 | d12 | air | asphere |
| 13 | 23.17 | 0.7 | 1.84666 / 23.8 | element 8 |
| 14 | 5.78 | 3.1 | 1.6779 / 50.6 | element 9 |
| 15 | -14.87 | d15 | air |  |
| 16 | infinity | 4.6 | 1.5168 / 64.2 | element 10 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -2E-04 | -7.9E-05 | 8.1E-06 | -5.6E-07 |
| 12 | 0 | 4.4E-04 | 7.5E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.3 | mm | 0.0212 | printed | Tables 1, 2 and 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 3 | mm | 0.02 | printed | Tables 1, 2 and 3 in text.md |
| f_2 | focal length | position 2 | 15.47 | mm | 0.0619 | printed | Tables 1, 2 and 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 3 | mm | 0.02 | printed | Tables 1, 2 and 3 in text.md |
| f_3 | focal length | position 3 | 30.8 | mm | 0.123 | printed | Tables 1, 2 and 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 3 | mm | 0.02 | printed | Tables 1, 2 and 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first d12 is printed as 2.75. Used here: 2.57 (two digits swapped). With it the focal length
  is 5.302 and the image distance 3.00, both as printed; 2.75 gives 5.326 and 2.96.
- The patent prints no F-number, field or stop position (it only says that there is a diaphragm
  between the second and the third group).
- The table was read by an AI from the text of the patent and traced before it was taken.
