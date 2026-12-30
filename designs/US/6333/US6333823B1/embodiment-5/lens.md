# Zoom lens, 9 elements, 7.47 to 21.11 mm, f/2.8 to 5.1

- lens: US6333823B1/embodiment-5
- source: US6333823B1
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.47 to 21.11
- f_number: 2.8 to 5.1
- half_field_deg: 33.4 to 12.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements and 2 aspheric surfaces. The focal length is 7.47 to 21.11 mm at f/2.8 to 5.1, with a half
field of 33.4 to 12.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.47 | 2.8 | 33.4 | 2.142 | 18.688 | 10.541 | 7.109 | 0.000308 |
| 2 | 19.65 | 4.7 | 13.2 | 11.85 | 8.981 | 2.223 | 15.427 | 0.00015 |
| 3 | 21.11 | 5.1 | 12.4 | 11.747 | 9.084 | 0.963 | 16.687 | 0.000212 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.104 | 5.471 | 1.48749 / 70.2 | element 1 |
| 2 | 1165.916 | d2 | air |  |
| 3 | 28.004 | 1.4 | 1.834 / 37.2 | element 2 |
| 4 | 9.984 | 4.036 | air |  |
| 5 | -25.841 | 1.4 | 1.804 / 46.6 | element 3 |
| 6 | 14.427 | 2.198 | air |  |
| 7 | 19.321 | 2.601 | 1.80518 / 25.4 | element 4 |
| 8 | -131.192 | d8 | air |  |
| 9 | infinity | d9 | air | stop in the patent, stop |
| 10 | 11.897 | 2.8 | 1.6691 / 55.4 | 9 in the patent, element 5, asphere |
| 11 | 483.24 | 0.1 | air | 10 in the patent |
| 12 | 9.679 | 2.9 | 1.48749 / 70.2 | 11 in the patent, element 6 |
| 13 | -63.43 | 0.1 | air | 12 in the patent |
| 14 | 27.029 | 1.3 | 1.80518 / 25.4 | 13 in the patent, element 7 |
| 15 | 6.763 | 2.577 | air | 14 in the patent |
| 16 | 15.397 | 2.3 | 1.6691 / 55.4 | 15 in the patent, element 8, asphere |
| 17 | 18.175 | d17 | air | 16 in the patent |
| 18 | 73.642 | 2.2 | 1.75 / 27.6 | 17 in the patent, element 9 |
| 19 | -43.715 | 3.674 | air | 18 in the patent |
| 20 | infinity | 1.4 | 1.51633 / 64.1 | 19 in the patent |
| 21 | infinity | d21 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | -1 | -1.524E-05 | -3.662E-07 |
| 16 | -1 | -1.465E-04 | -2.765E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.47 | mm | 0.0299 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 19.65 | mm | 0.0786 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 21.11 | mm | 0.0844 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 16, K. The table gives 1, and this file uses -1 (another sign). Of all
  changes of one number it makes the picture sharpest: the blur on the axis is about 29 times
  smaller, and over the field about 7 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
