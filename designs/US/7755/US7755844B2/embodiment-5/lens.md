# Zoom lens, 16 elements, 10.51 to 107.09 mm

- lens: US7755844B2/embodiment-5
- source: US7755844B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 10.51 to 107.09
- f_number: not given
- half_field_deg: 10.51 to 5.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus equipped with the
zoom lens and method for forming an image of an object and varying a focal length". It has 16
elements and 3 aspheric surfaces. The focal length is 10.51 to 107.09 mm, with a half field of 10.51
to 5.25 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d26 | d36 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.51 | not given | not given | 1.3 | 19.3989 | 6.0878 | 2.5 | 0.499727 |
| 2 | 28.192 | not given | 10.51 | 10.8833 | 8.1858 | 3.3311 | 19.4292 | 0.497148 |
| 3 | 70 | not given | 10.51 | 24.2578 | 3.4362 | 1.9099 | 35.525 | 0.49199 |
| 4 | 107.0899 | not given | 5.255 | 29.0793 | 1.3 | 1.2 | 43.7557 | 0.488246 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.933 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 30.54 | 4.88 | 1.497 / 81.54 | element 2 |
| 3 | 243.7557 | 0.5 | air |  |
| 4 | 52.2061 | 3 | 1.65844 / 50.88 | element 3 |
| 5 | 314.5167 | d5 | air |  |
| 6 | 400 | 1 | 1.80139 / 45.45 | element 4 |
| 7 | 11.8775 | 3.52 | air | asphere |
| 8 | -42.8819 | 0.85 | 1.7725 / 49.6 | element 5 |
| 9 | 21.5771 | 0.1 | air |  |
| 10 | 21.3255 | 3.22 | 1.8081 / 22.76 | element 6 |
| 11 | -30.3888 | 0.45 | air |  |
| 12 | -22.5541 | 0.85 | 1.755 / 52.32 | element 7 |
| 13 | 243.2082 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 18.2993 | 2.37 | 1.618 / 63.33 | element 8 |
| 16 | -30.7489 | 0.1 | air |  |
| 17 | 29.3039 | 2.43 | 1.497 / 81.54 | element 9 |
| 18 | -16.1386 | 0.8 | 1.883 / 40.76 | element 10 |
| 19 | 98.65 | 1.74 | air |  |
| 20 | -9.2926 | 0.9 | 1.80139 / 45.45 | element 11 |
| 21 | -12.426 | d21 | air | asphere |
| 22 | 25.3953 | 2.73 | 1.618 / 63.33 | element 12 |
| 23 | -18.1158 | 0.5 | air | asphere |
| 24 | 18.3397 | 3.07 | 1.603 / 65.44 | element 13 |
| 25 | -20.5837 | 1.07 | 1.7725 / 49.6 | element 14 |
| 26 | 12.6024 | d26 | air |  |
| 27 | 31.5264 | 2.95 | 1.497 / 81.54 | element 15 |
| 28 | -83.3169 | 1.3 | air |  |
| 29 | -55.6734 | 0.85 | 1.755 / 52.32 | element 16 |
| 30 | 254.3544 | 7.83 | air |  |
| 31 | infinity | 1 | 1.5168 / 64.12 |  |
| 32 | infinity | 1.5 | air |  |
| 33 | infinity | 1.87 | 1.5168 / 64.12 |  |
| 34 | infinity | 0.4 | air |  |
| 35 | infinity | 0.7 | 1.5168 / 64.12 |  |
| 36 | infinity | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.3712 | -5.4948E-05 | -6.0657E-07 | 2.3336E-09 | -9.4454E-11 |
| 21 | -0.0794 | -7.3557E-05 | -1.0278E-06 | 6.5107E-09 | -1.348E-10 |
| 23 | 1.4384 | 1.4932E-04 | 5.1226E-07 | -8.8221E-09 | 8.9061E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.51 | mm | 0.042 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 28.192 | mm | 0.113 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |
| f_4 | focal length | position 4 | 107.0899 | mm | 0.428 | printed | TABLE-US-00017 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.5 | mm | 0.0535 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
