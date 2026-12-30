# Zoom lens, 5 elements, 4.70 to 11.75 mm, f/3.7 to 5.9

- lens: US7177096B2/embodiment-6
- source: US7177096B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.70 to 11.75
- f_number: 3.7 to 5.9
- half_field_deg: 34.6 to 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 4.70 to 11.75 mm at f/3.7 to 5.9, with a half field of 34.6
to 13.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 4.70 | 3.7 | 34.6 | 6.72 | 5.1 | 1.032507 |
| 2 | 7.00 | 4.4 | 23 | 3.23 | 6.77 | 1.032463 |
| 3 | 11.75 | 5.9 | 13.9 | 0.34 | 10.21 | 1.053117 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.85 / 40 | element 1 |
| 2 | 3.787 | 1.14 | air |  |
| 3 | 8.272 | 0.85 | 1.83293 / 24.1 | element 2, asphere |
| 4 | 48.25 | d4 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 3.352 | 1.17 | 1.81 / 41 | element 3, asphere |
| 7 | 250 | 1 | 1.81836 / 24.6 | element 4 |
| 8 | 3.153 | 1.35 | 1.58636 / 60.9 | element 5 |
| 9 | 13.802 | d9 | air | asphere |
| 10 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 0.00046256 | 2.2543e-05 | 5.1293e-06 |
| 4 | 0 | -0.0005 |  |  |
| 6 | 0 | -0.00018802 | -1.3073e-05 |  |
| 9 | 0 | 0.011451 | 0.0025577 | 2.2e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.70 | mm | 0.0188 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 7.00 | mm | 0.028 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 11.75 | mm | 0.047 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.02 | mm | 0.0163 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.02 | mm | 0.0162 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.02 | mm | 0.0431 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the stop only in words, 0.2 in front of its surface 5. It is surface 5 here, so
  the later surfaces have a number that is higher by one than in the patent.
