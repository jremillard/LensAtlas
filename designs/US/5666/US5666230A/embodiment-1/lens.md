# Zoom lens, 14 elements, 20.5 to 34 mm, f/2.89

- lens: US5666230A/embodiment-1
- source: US5666230A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.5 to 34
- f_number: 2.89
- half_field_deg: 47.6 to 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 14 elements and one aspheric
surface. The focal length is 20.5 to 34 mm at f/2.89, with a half field of 47.6 to 32.3 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 20.5 | 2.89 | 47.6 | 17.8289 | 3.5982 | 9.147 | 38.600105 |
| 2 | 28 | 2.89 | not given | 6.3818 | 8.1846 | 4.5606 | 45.152587 |
| 3 | 34 | 2.89 | 32.3 | 1.5051 | 11.7305 | 1.0148 | 50.218525 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.529 | 2.5 | 1.77279 / 49.4 | element 1, asphere |
| 2 | 19.409 | 13 | air |  |
| 3 | -82.454 | 2 | 1.78797 / 47.5 | element 2 |
| 4 | 38.992 | 2.8 | air |  |
| 5 | 153.969 | 4 | 1.75692 / 31.6 | element 3 |
| 6 | -153.969 | 0.2 | air |  |
| 7 | 34.815 | 3.5 | 1.75692 / 31.6 | element 4 |
| 8 | 51.692 | d8 | air |  |
| 9 | 43.02 | 1.2 | 1.71736 / 29.5 | element 5 |
| 10 | 22.359 | 5.5 | 1.5186 / 69.9 | element 6 |
| 11 | -56.755 | 3.3045 | air |  |
| 12 | 48.361 | 3 | 1.713 / 53.9 | element 7 |
| 13 | 436.187 | d13 | air |  |
| 14 | -63.76 | 1.2 | 1.7481 / 52.3 | element 8 |
| 15 | 22.25 | 4 | 1.80518 / 25.4 | element 9 |
| 16 | 76.693 | d16 | air |  |
| 17 | 28.759 | 3 | 1.65844 / 50.8 | element 10 |
| 18 | 68.431 | 1.5 | air |  |
| 19 | 67.908 | 2 | 1.7847 / 26.1 | element 11 |
| 20 | 27.642 | 2.5 | air |  |
| 21 | 2058.323 | 4 | 1.79668 / 45.4 | element 12 |
| 22 | -50.144 | 0.2 | air |  |
| 23 | 105.997 | 8 | 1.6228 / 57 | element 13 |
| 24 | -20.35 | 1.7 | 1.86074 / 23 | element 14 |
| 25 | -44.631 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.78E-06 | 4.468E-09 | -7.609E-12 | 1.215E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.5995 | mm | 0.154 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.1515 | mm | 0.181 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.217 | mm | 0.201 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it stands in front of the third lens group. It does not say at what distance, so surface 14
  next to it is used.
- The patent prints the cone constant k = 0.1000 x 10 = 1. The formula is a picture. As in other
  patents with this notation, 1 is read as a sphere, K = 0.
