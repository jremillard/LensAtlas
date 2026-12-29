# Zoom lens, 17 elements, 1199.91 to 1700 mm, f/5.8 to 8.3

- lens: US5442486A/embodiment-3
- source: US5442486A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1199.91 to 1700
- f_number: 5.8 to 8.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Super-telephoto zoom lens". It has 17 elements
with spherical surfaces only. The focal length is 1199.91 to 1700 mm at f/5.8 to 8.3. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 16. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d15 | d22 | d30 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 1199.9096 | 5.8 | not given | 233.7516 | 48.2579 | 96.4065 | 132.9231 |
| 2 | 1450 | not given | not given | 244.9509 | 23.667 | 109.7981 | 132.9245 |
| 3 | 1700 | 8.3 | not given | 253.3945 | 2.8055 | 122.216 | 132.9261 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 334.07 | 29 | 1.49782 / 82.6 | element 1 |
| 2 | -697.105 | 0.3 | air |  |
| 3 | 272.401 | 29 | 1.49782 / 82.6 | element 2 |
| 4 | -738.737 | 5.4 | air |  |
| 5 | -622.569 | 8 | 1.7495 / 35.2 | element 3 |
| 6 | 755.386 | 154.7133 | air |  |
| 7 | 1509.901 | 8.5 | 1.80458 / 25.5 | element 4 |
| 8 | -270 | 4.9 | 1.717 / 48.1 | element 5 |
| 9 | 211.997 | 9 | air |  |
| 10 | -284.49 | 10.52 | 1.80458 / 25.5 | element 6 |
| 11 | -114.043 | 3 | 1.80454 / 39.6 | element 7 |
| 12 | 664.955 | 27.9834 | air |  |
| 13 | 6972.539 | 6.19 | 1.7495 / 35.2 | element 8 |
| 14 | 404.029 | 12 | 1.49782 / 82.6 | element 9 |
| 15 | -192.298 | d15 | air |  |
| 16 | 200.063 | 7.25 | 1.74 / 28.3 | element 10 |
| 17 | -111.252 | 2.88 | 1.74443 / 49.5 | element 11 |
| 18 | 120.213 | 6.26 | air |  |
| 19 | -162.834 | 3.68 | 1.78797 / 47.5 | element 12 |
| 20 | 586.778 | 0.1 | air |  |
| 21 | 56.717 | 4 | 1.6516 / 58.5 | element 13 |
| 22 | 55.892 | d22 | air |  |
| 23 | 93.044 | 7.57 | 1.64 / 60 | element 14 |
| 24 | -258.116 | 3.4 | 1.79631 / 40.9 | element 15 |
| 25 | 98.248 | 4.25 | air |  |
| 26 | 272.13 | 6.89 | 1.48749 / 70.2 | element 16 |
| 27 | -133.308 | 4.25 | air |  |
| 28 | 121.945 | 4.85 | 1.48749 / 70.2 | element 17 |
| 29 | 631.415 | 50 | air |  |
| 30 | infinity | d30 | air |  |
| 31 | infinity | 2 | 1.5168 / 64.1 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1199.9096 | mm | 4.8 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 1450 | mm | 5.8 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 1700 | mm | 6.8 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 132.9194 | mm | 0.6 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 132.9194 | mm | 0.725 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 132.9194 | mm | 0.85 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it lies between the first and the second lens unit. It does not say at what distance, so
  surface 16 next to it is used.
