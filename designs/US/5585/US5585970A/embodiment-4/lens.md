# Zoom lens, 12 elements, 24.705 to 101.891 mm, f/3.6 to 5.75

- lens: US5585970A/embodiment-4
- source: US5585970A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.705 to 101.891
- f_number: 3.6 to 5.75
- half_field_deg: 42.6 to 11.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with high zoom ratio". It has 12
elements and 2 aspheric surfaces. The focal length is 24.705 to 101.891 mm at f/3.6 to 5.75, with a
half field of 42.6 to 11.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 24.7046 | 3.6 | 42.6 | 58.2502 | 2.7899 | 17.19 | 37.997135 |
| 2 | 49.0058 | not given | not given | 19.3312 | 8.1882 | 9.5718 | 55.195838 |
| 3 | 101.8905 | 5.75 | 11.85 | 2 | 12.0878 | 2 | 98.730792 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 193.5896 | 2 | 1.81584 / 46.54 | element 1 |
| 2 | 27.2849 | 7.9573 | air |  |
| 3 | 155.4207 | 2 | 1.48749 / 70.45 | element 2, asphere |
| 4 | 32.5605 | 0.2038 | air |  |
| 5 | 30.8988 | 5.6593 | 1.84666 / 23.83 | element 3 |
| 6 | 54.0189 | d6 | air |  |
| 7 | 34.5395 | 1.1 | 1.84666 / 23.83 | element 4 |
| 8 | 22.5757 | 5.3891 | 1.48749 / 70.45 | element 5 |
| 9 | -266.6545 | 0.1 | air |  |
| 10 | 35.1228 | 3.7705 | 1.48749 / 70.45 | element 6 |
| 11 | -22979.976 | 0.1 | air |  |
| 12 | 40.623 | 3.1585 | 1.48749 / 70.45 | element 7 |
| 13 | 333.551 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | -67.0372 | 2.5198 | 1.84666 / 23.83 | element 8 |
| 16 | -26.3749 | 1 | 1.51742 / 52.16 | element 9 |
| 17 | 115.6416 | 0.7411 | air |  |
| 18 | -126.6914 | 1.1 | 1.81584 / 46.54 | element 10 |
| 19 | 72.517 | d19 | air |  |
| 20 | 806.8021 | 1.2 | 1.84666 / 23.83 | element 11, asphere |
| 21 | 41.8981 | 4.2707 | 1.81584 / 46.54 | element 12 |
| 22 | -75.7538 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.093E-06 | 5.745E-09 | -9.632E-12 | 1.871E-14 |
| 20 | 0 | -1.008E-05 | -1.253E-08 | -1.03E-10 | 3.724E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7046 | mm | 0.0988 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.9972 | mm | 0.152 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 49.0058 | mm | 0.196 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 55.1959 | mm | 0.221 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 101.8905 | mm | 0.408 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 98.7309 | mm | 0.395 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
