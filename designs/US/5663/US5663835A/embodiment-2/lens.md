# Zoom lens, 14 elements, 36.1 to 102.999 mm, f/3.66 to 4.46

- lens: US5663835A/embodiment-2
- source: US5663835A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 102.999
- f_number: 3.66 to 4.46
- half_field_deg: 32.25 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Inner focus zoom lens". It has 14 elements and one
aspheric surface. The focal length is 36.1 to 102.999 mm at f/3.66 to 4.46, with a half field of
32.25 to 11.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d16 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 36.1002 | 3.66 | 32.25 | 1.5 | 16.3678 | 9.2981 | 40.127481 |
| 2 | 61.9996 | not given | not given | 9.3069 | 8.3813 | 3.7667 | 50.784541 |
| 3 | 102.9987 | 4.46 | 11.3 | 17.4721 | 1.2 | 3.9133 | 55.283244 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.1924 | 1 | 1.86074 / 23 | element 1 |
| 2 | 54.3963 | 11.5202 | 1.5168 / 64.12 | element 2 |
| 3 | -165.3482 | 0.1 | air |  |
| 4 | 39.723 | 6.4209 | 1.7481 / 52.28 | element 3 |
| 5 | 169.1827 | d5 | air |  |
| 6 | 65.9992 | 1 | 1.67025 / 57.53 | element 4, asphere |
| 7 | 14.4456 | 6.1988 | air |  |
| 8 | -24.7662 | 1 | 1.7481 / 52.28 | element 5 |
| 9 | 26.6687 | 3.0582 | 1.86074 / 23 | element 6 |
| 10 | 190.9738 | 0.1 | air |  |
| 11 | 33.0077 | 2.0674 | 1.80458 / 25.49 | element 7 |
| 12 | 52.6947 | d12 | air |  |
| 13 | infinity | 1.25 | air | stop |
| 14 | 68.5433 | 4.8847 | 1.51835 / 60.27 | element 8 |
| 15 | -15.2964 | 1 | 1.80384 / 33.89 | element 9 |
| 16 | -25.8558 | d16 | air |  |
| 17 | 22.3551 | 6.4273 | 1.50137 / 56.46 | element 10 |
| 18 | -21.9904 | 1 | 1.79631 / 40.9 | element 11 |
| 19 | 64.7555 | 4.9635 | air |  |
| 20 | -173.1803 | 4.2913 | 1.65844 / 50.84 | element 12 |
| 21 | -23.3359 | 5.7549 | air |  |
| 22 | 69.017 | 3.5924 | 1.62041 / 60.12 | element 13 |
| 23 | -57.0732 | 2.2037 | air |  |
| 24 | -21.3551 | 1 | 1.79631 / 40.9 | element 14 |
| 25 | -207.7394 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -5.156E-06 | 9.915E-09 | -1.265E-10 | 2.738E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1002 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.1275 | mm | 0.161 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 61.9996 | mm | 0.248 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.7846 | mm | 0.203 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 102.9987 | mm | 0.412 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.2833 | mm | 0.221 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
