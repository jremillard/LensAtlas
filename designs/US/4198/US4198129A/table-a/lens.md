# Zoom lens for small film cameras, 11 elements, 12.2 to 34.5 mm

- lens: US4198129A/table-a
- source: US4198129A
- example: TABLES A and B in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 7
- object: infinity
- focal_length_mm: 12.19 to 34.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Bolex International S.A. from the patent "Varifocal lens system with three moving
components". It has 11 elements with spherical surfaces only. The focal length is 12.19 to 34.5 mm.
The table gives 7 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 4.05 behind surface 13, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d2 | d6 | d8 | d10 | d21 |
|---|---|---|---|---|---|---|
| 1 | 12.19 | 15.1 | 0.09 | 15.05 | 0.8 | 8.77 |
| 2 | 17.51 | 10.07 | 5.11 | 10.03 | 5.83 | 8.77 |
| 3 | 20.5 | 7.72 | 7.23 | 7.91 | 8.19 | 8.77 |
| 4 | 22.55 | 6.14 | 8.49 | 6.65 | 9.76 | 8.78 |
| 5 | 26.69 | 3.79 | 10.84 | 4.3 | 12.11 | 8.77 |
| 6 | 31.82 | 1.28 | 13.36 | 1.78 | 14.62 | 8.77 |
| 7 | 34.5 | 0.02 | 14.61 | 0.76 | 15.65 | 8.76 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 581.26 | 1.25 | 1.781 / 37.09 | element 1 |
| 2 | 43.68 | d2 | air |  |
| 3 | 50.39 | 4.85 | 1.607 / 59.46 | element 2 |
| 4 | -93.22 | 0.09 | air |  |
| 5 | 21.86 | 4.85 | 1.607 / 59.46 | element 3 |
| 6 | 52.6 | d6 | air |  |
| 7 | -57.22 | 0.8 | 1.788 / 47.39 | element 4 |
| 8 | 20.805 | d8 | air |  |
| 9 | 24.71 | 3.12 | 1.487 / 70.41 | element 5 |
| 10 | -48.55 | d10 | air |  |
| 11 | 8.075 | 1 | 1.517 / 52.2 | element 6 |
| 12 | 5.64 | 1.71 | 1.518 / 65.05 | element 7 |
| 13 | 5.96 | 8.1 | air |  |
| 14 | 16 | 1.9 | 1.693 / 53.33 | element 8 |
| 15 | -16 | 3.75 | air |  |
| 16 | -8.69 | 3.4 | 1.728 / 28.41 | element 9 |
| 17 | 17.9 | 2.2 | air |  |
| 18 | -14.44 | 1.7 | 1.696 / 56.18 | element 10 |
| 19 | -7.9 | 0.1 | air |  |
| 20 | 33 | 1.22 | 1.696 / 56.18 | element 11 |
| 21 | -21.6 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.19 | mm | 0.0488 | printed | TABLES A and B in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.77 | mm | 0.06 | printed | TABLES A and B in text.md |
| f_2 | focal length | position 2 | 17.51 | mm | 0.07 | printed | TABLES A and B in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 8.77 | mm | 0.06 | printed | TABLES A and B in text.md |
| f_3 | focal length | position 3 | 20.5 | mm | 0.082 | printed | TABLES A and B in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 8.77 | mm | 0.06 | printed | TABLES A and B in text.md |
| f_4 | focal length | position 4 | 22.55 | mm | 0.0902 | printed | TABLES A and B in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 8.78 | mm | 0.06 | printed | TABLES A and B in text.md |
| f_5 | focal length | position 5 | 26.69 | mm | 0.107 | printed | TABLES A and B in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 8.77 | mm | 0.06 | printed | TABLES A and B in text.md |
| f_6 | focal length | position 6 | 31.82 | mm | 0.127 | printed | TABLES A and B in text.md |
| bf_6 | paraxial focus from the last surface | position 6 | 8.77 | mm | 0.06 | printed | TABLES A and B in text.md |
| f_7 | focal length | position 7 | 34.5 | mm | 0.138 | printed | TABLES A and B in text.md |
| bf_7 | paraxial focus from the last surface | position 7 | 8.76 | mm | 0.06 | printed | TABLES A and B in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent only names this space as the place of the diaphragm.
- The aperture is not printed.
- The calculated image distances are 0.04 mm longer than printed at every position. The rounding of
  the short radii behind surface 11 explains that.
- The table was read by an AI from the text of the patent and traced before it was taken.
