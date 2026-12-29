# Zoom lens, 13 elements, 35.996 to 102 mm, f/2.9

- lens: US5191476A/embodiment-3
- source: US5191476A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.996 to 102
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Great relative aperture zoom lens". It has 13
elements and 2 aspheric surfaces. The focal length is 35.996 to 102 mm at f/2.9. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 35.9965 | 2.9 | not given | 3.8115 | 19.5387 | 21.0986 | 38.118158 |
| 2 | 59.9998 | 2.9 | not given | 15.897 | 11.6067 | 18.2634 | 47.786112 |
| 3 | 101.9998 | 2.9 | not given | 26.6032 | 4.0902 | 16.2417 | 56.349997 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.457 | 2.5 | 1.86074 / 23 | element 1 |
| 2 | 73.024 | 11.5 | 1.5168 / 64.1 | element 2 |
| 3 | -189.533 | 0.1 | air |  |
| 4 | 44.101 | 8.5 | 1.62041 / 60.1 | element 3 |
| 5 | 106.011 | d5 | air |  |
| 6 | 103.749 | 1.5 | 1.77279 / 49.5 | element 4, asphere |
| 7 | 18.09 | 6.5 | air |  |
| 8 | -26.398 | 1.5 | 1.79668 / 45.4 | element 5 |
| 9 | 125.417 | 0.2 | air |  |
| 10 | 48.765 | 9 | 1.69911 / 27.8 | element 6 |
| 11 | -15.829 | 1.5 | 1.84042 / 43.4 | element 7 |
| 12 | -69.654 | d12 | air |  |
| 13 | 83.09 | 4.5 | 1.5168 / 64.1 | element 8 |
| 14 | -73.258 | 0.2 | air |  |
| 15 | 38.601 | 11 | 1.51823 / 58.9 | element 9 |
| 16 | -29.849 | 2 | 1.86074 / 23 | element 10 |
| 17 | -138.715 | d17 | air |  |
| 18 | 60.854 | 6 | 1.79631 / 40.9 | element 11 |
| 19 | -91.396 | 0.1 | air |  |
| 20 | 72.68 | 5 | 1.51823 / 58.9 | element 12 |
| 21 | -61.765 | 3.5 | air |  |
| 22 | -35.691 | 2 | 1.90265 / 35.7 | element 13, asphere |
| 23 | 105.287 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.056E-06 | 1.251E-08 | -8.668E-11 | 2.457E-13 |
| 22 | 0 | -4.476E-06 | 1.07E-08 | -4.857E-11 | 1.316E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9965 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.1196 | mm | 0.152 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 59.9998 | mm | 0.24 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.788 | mm | 0.191 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 101.9998 | mm | 0.408 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.3529 | mm | 0.225 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is on the object side of the third lens group, which begins with
  surface 13.
- The text says that the F-number of the embodiments is 2.9. It prints no field for this embodiment,
  only "a wide angle of view exceeding a maximum of 60 degrees" (full angle) for the invention.
