# Zoom lens, 13 elements, 35.999 to 102.994 mm, f/3.6 to 4.6

- lens: US5000551A/embodiment-3
- source: US5000551A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.999 to 102.994
- f_number: 3.6 to 4.6
- half_field_deg: 32.3 to 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 13 elements and one aspheric
surface. The focal length is 35.999 to 102.994 mm at f/3.6 to 4.6, with a half field of 32.3 to 11.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 13. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 35.9988 | 3.6 | 32.3 | 1.1646 | 14.8379 | 10.3479 | 40.586477 |
| 2 | 59.9982 | not given | not given | 11.9945 | 8.6437 | 9.6336 | 49.828795 |
| 3 | 102.9942 | 4.6 | 11.4 | 22.1327 | 2.3302 | 9.48 | 58.478297 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.145 | 1.5 | 1.80458 / 25.5 | element 1 |
| 2 | 52.949 | 7.9 | 1.5186 / 69.9 | element 2 |
| 3 | -110.566 | 0.1 | air |  |
| 4 | 31.984 | 3.8 | 1.6968 / 55.6 | element 3 |
| 5 | 48.957 | d5 | air |  |
| 6 | 49.087 | 1.8 | 1.80411 / 46.5 | element 4, asphere |
| 7 | 13.558 | 5.4 | air |  |
| 8 | -26.793 | 1.2 | 1.80411 / 46.5 | element 5 |
| 9 | 114.932 | 0.2 | air |  |
| 10 | 30.047 | 3.3 | 1.86074 / 23 | element 6 |
| 11 | -114.188 | 1.2 | 1.77279 / 49.4 | element 7 |
| 12 | 110.881 | d12 | air |  |
| 13 | 52.088 | 3.2 | 1.51835 / 60.3 | element 8 |
| 14 | -42.661 | 0.1 | air |  |
| 15 | 19.984 | 6.2 | 1.5168 / 64.1 | element 9 |
| 16 | -25.974 | 3 | 1.80384 / 33.9 | element 10 |
| 17 | 49.762 | d17 | air |  |
| 18 | 100.778 | 3.5 | 1.72342 / 37.9 | element 11 |
| 19 | -31.102 | 0.1 | air |  |
| 20 | 146.905 | 3 | 1.80384 / 33.9 | element 12 |
| 21 | -60.597 | 2.5 | air |  |
| 22 | -20.403 | 1.2 | 1.80458 / 25.5 | element 13 |
| 23 | -3247.71 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -6.974E-06 | -4.332E-08 | 2.56E-10 | -1.31E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9988 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.5897 | mm | 0.162 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 59.9982 | mm | 0.24 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.8335 | mm | 0.199 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 102.9942 | mm | 0.412 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.4844 | mm | 0.234 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that it lies between the second and the third lens group. It does not
  say at what distance, so surface 13 next to it is used.
