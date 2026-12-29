# Zoom lens, 14 elements, 36.028 to 102 mm, f/2.9

- lens: US5191476A/embodiment-6
- source: US5191476A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.028 to 102
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Great relative aperture zoom lens". It has 14
elements and 2 aspheric surfaces. The focal length is 36.028 to 102 mm at f/2.9. The table gives 3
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

| position | focal length | F-number | half field (deg) | d5 | d14 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 36.0279 | 2.9 | not given | 0.9353 | 17.6849 | 21.848 | 38.95803 |
| 2 | 59.9999 | 2.9 | not given | 12.749 | 9.5974 | 18.9487 | 49.94555 |
| 3 | 102 | 2.9 | not given | 24.58 | 2.3965 | 17.9842 | 58.11151 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.026 | 2.5 | 1.86074 / 23 | element 1 |
| 2 | 56.167 | 8 | 1.5168 / 64.1 | element 2 |
| 3 | 856.519 | 0.1 | air |  |
| 4 | 47.298 | 6.8 | 1.60311 / 60.6 | element 3 |
| 5 | 256.673 | d5 | air |  |
| 6 | -493.392 | 2 | 1.6968 / 55.6 | element 4, asphere |
| 7 | 19.765 | 6.5 | air |  |
| 8 | -73.976 | 3.5 | 1.69911 / 27.8 | element 5 |
| 9 | -32.755 | 2 | air |  |
| 10 | -22.259 | 1.8 | 1.79668 / 45.4 | element 6 |
| 11 | -117.348 | 0.1 | air |  |
| 12 | 51.581 | 8 | 1.69911 / 27.8 | element 7 |
| 13 | -25.391 | 1.8 | 1.84042 / 43.3 | element 8 |
| 14 | 270.537 | d14 | air |  |
| 15 | 96.752 | 5.8 | 1.4645 / 65.8 | element 9 |
| 16 | -56.649 | 0.2 | air |  |
| 17 | 35.498 | 12 | 1.51823 / 58.9 | element 10 |
| 18 | -31.779 | 2 | 1.86074 / 23 | element 11 |
| 19 | -205.042 | d19 | air |  |
| 20 | 46.604 | 6.5 | 1.79631 / 40.9 | element 12 |
| 21 | -64.806 | 0.1 | air |  |
| 22 | 54.365 | 3.8 | 1.51823 / 58.9 | element 13 |
| 23 | -458.484 | 2.6 | air |  |
| 24 | -39.139 | 2 | 1.90265 / 35.7 | element 14, asphere |
| 25 | 60.351 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.786E-06 | -8.848E-09 | 1.576E-11 | -5.695E-15 |
| 24 | 0 | -4.387E-06 | 1.674E-08 | -6.617E-11 | 1.724E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0279 | mm | 0.144 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 59.9999 | mm | 0.24 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.9564 | mm | 0.156 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 49.9431 | mm | 0.2 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.1086 | mm | 0.232 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Aperture: the F-number is from the text ("the F number amounts to as great as 2.9"), not from the
  lens table.
- Stop: the text puts the aperture stop on the object side of the third lens group. It does not say
  at what distance, so surface 15 next to it is used.
