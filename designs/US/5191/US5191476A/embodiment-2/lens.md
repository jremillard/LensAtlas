# Zoom lens, 17 elements, 36 to 102.001 mm, f/2.9

- lens: US5191476A/embodiment-2
- source: US5191476A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102.001
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Great relative aperture zoom lens". It has 17
elements and 2 aspheric surfaces. The focal length is 36 to 102.001 mm at f/2.9. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d19 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 35.9999 | 2.9 | not given | 4.0893 | 18.1332 | 15.931 | 43.12101 |
| 2 | 60 | 2.9 | not given | 19.2524 | 11.6433 | 9.7578 | 51.887091 |
| 3 | 102.0008 | 2.9 | not given | 32.4768 | 5.5205 | 6.587 | 58.127006 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.001 | 2.2 | 1.86074 / 23 | element 1 |
| 2 | 77.254 | 11.5 | 1.5186 / 70 | element 2 |
| 3 | -264.69 | 0.1 | air |  |
| 4 | 46.775 | 8.5 | 1.62041 / 60.1 | element 3 |
| 5 | 121.025 | d5 | air |  |
| 6 | 829.431 | 1.7 | 1.7481 / 52.3 | element 4 |
| 7 | 22 | 0.03 | 1.49712 / 55.9 | element 5 |
| 8 | 19.522 | 5.55 | air | asphere |
| 9 | -68.286 | 2.5 | 1.59507 / 35.5 | element 6 |
| 10 | -31.061 | 1.7 | 1.79668 / 45.4 | element 7 |
| 11 | 62.248 | 0.35 | air |  |
| 12 | 34.73 | 9 | 1.69911 / 27.8 | element 8 |
| 13 | -14.755 | 1.7 | 1.86994 / 39.8 | element 9 |
| 14 | -292.136 | d14 | air |  |
| 15 | 94.29 | 4.3 | 1.4645 / 65.8 | element 10 |
| 16 | -100.001 | 3 | air |  |
| 17 | 46.323 | 10.3 | 1.51823 / 58.9 | element 11 |
| 18 | -27.173 | 2 | 1.86074 / 23 | element 12 |
| 19 | -77.467 | d19 | air |  |
| 20 | 57.255 | 6 | 1.79631 / 40.9 | element 13 |
| 21 | -75.244 | 0.15 | air |  |
| 22 | 30.552 | 3.9 | 1.56883 / 56 | element 14 |
| 23 | 88.801 | 3.35 | air |  |
| 24 | -97.793 | 1.85 | 1.80384 / 33.9 | element 15 |
| 25 | 28.388 | 4.8 | air |  |
| 26 | -80.75 | 0.05 | 1.49712 / 55.9 | element 16, asphere |
| 27 | -70 | 2.5 | 1.51823 / 58.9 | element 17 |
| 28 | -50.329 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -4.461E-06 | -1.156E-07 | 6.83E-10 | -4.316E-12 |
| 26 | 0 | -9.459E-06 | -3.31E-08 | 1.96E-10 | -6.054E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9999 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.123 | mm | 0.172 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.8897 | mm | 0.208 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 102.0008 | mm | 0.408 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.1296 | mm | 0.233 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the F-number is from the text ("the F number amounts to as great as 2.9"), not from the
  lens table.
- Stop: the text puts the aperture stop inside the third lens group. It does not say at what
  distance, so surface 15 next to it is used.
