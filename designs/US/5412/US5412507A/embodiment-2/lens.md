# Zoom lens, 17 elements, 36 to 102 mm, f/2.9

- lens: US5412507A/embodiment-2
- source: US5412507A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 2.9
- half_field_deg: 31.4 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Great aperture zoom lens". It has 17 elements and
2 aspheric surfaces. The focal length is 36 to 102 mm at f/2.9, with a half field of 31.4 to 11.8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 2.9 | 31.4 | 2.8253 | 15.9704 | 14.8202 | 38.004553 |
| 2 | 60 | 2.9 | not given | 14.691 | 8.8152 | 10.1098 | 46.795991 |
| 3 | 102 | 2.9 | 11.8 | 25.1765 | 1.9895 | 6.45 | 53.750824 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.974 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 60.149 | 10.5 | 1.64 / 60 | element 2 |
| 3 | -348.923 | 0.1 | air |  |
| 4 | 37.372 | 6 | 1.64 / 60 | element 3 |
| 5 | 63.013 | d5 | air |  |
| 6 | 83.553 | 1.5 | 1.713 / 53.9 | element 4, asphere |
| 7 | 19.738 | 6.75 | air |  |
| 8 | -31.93 | 1.6 | 1.84042 / 43.3 | element 5 |
| 9 | 20.195 | 3.8 | 1.64831 / 33.7 | element 6 |
| 10 | 80.799 | 0.35 | air |  |
| 11 | 45.342 | 6.3 | 1.80458 / 25.5 | element 7 |
| 12 | -24.924 | 0.3 | air |  |
| 13 | -23.841 | 1.5 | 1.90265 / 35.7 | element 8 |
| 14 | -242.922 | d14 | air |  |
| 15 | 92.536 | 10 | 1.5168 / 64.1 | element 9 |
| 16 | -22.482 | 1.6 | 1.79631 / 40.9 | element 10 |
| 17 | -56.576 | 0.1 | air |  |
| 18 | 42.872 | 9 | 1.5168 / 64.1 | element 11 |
| 19 | -35.556 | 1.6 | 1.90265 / 35.7 | element 12 |
| 20 | -100.536 | d20 | air |  |
| 21 | 72.267 | 10 | 1.713 / 53.9 | element 13 |
| 22 | -26.741 | 1.8 | 1.79631 / 40.9 | element 14 |
| 23 | -54.468 | 0.1 | air |  |
| 24 | 39.489 | 6 | 1.62041 / 60.1 | element 15 |
| 25 | 747.861 | 5.05 | air |  |
| 26 | -42.878 | 1.8 | 1.84042 / 43.3 | element 16 |
| 27 | 40.245 | 4.3 | air |  |
| 28 | 80.1 | 3.6 | 1.5168 / 64.1 | element 17, asphere |
| 29 | -179.052 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 18.3962 | 2.6631E-06 | -1.7939E-08 | 7.3927E-11 | -1.0574E-13 |
| 28 | -23.8385 | -6.2356E-07 | 5.1236E-09 | -2.985E-11 | 7.3686E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.0007 | mm | 0.152 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.79 | mm | 0.187 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.741 | mm | 0.215 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 6, A6. The table of this example prints 1.7939E-08. The patent prints
  the same digits in another place as -1.7939E-08. With that the blur on the axis is about 5 times
  smaller, and over the field about 9 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it immediately in front of the third lens unit. It does not say at what
  distance, so surface 15 next to it is used.
