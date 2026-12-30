# Zoom lens, 5 elements, 4.70 to 14.10 mm, f/3.5 to 6.7

- lens: US7177096B2/embodiment-9
- source: US7177096B2
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.70 to 14.10
- f_number: 3.5 to 6.7
- half_field_deg: 34.1 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 4.70 to 14.10 mm at f/3.5 to 6.7, with a half field of 34.1
to 11.6 degrees. The table gives 3 positions.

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
| 1 | 4.70 | 3.5 | 34.1 | 9.09 | 5.3 | 1.027461 |
| 2 | 7.00 | 4.2 | 23 | 4.81 | 6.99 | 1.02738 |
| 3 | 14.10 | 6.7 | 11.6 | 0.41 | 12.19 | 1.042444 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.583 | 0.5 | 1.85 / 40 | element 1 |
| 2 | 3.912 | 1.34 | air |  |
| 3 | 8.149 | 0.89 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 21.546 | d4 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 3.882 | 1.25 | 1.82305 / 45.7 | element 3, asphere |
| 7 | 250 | 1.4 | 1.74649 / 31.7 | element 4 |
| 8 | 2.363 | 1.6 | 1.58636 / 60.9 | element 5 |
| 9 | 18.868 | d9 | air | asphere |
| 10 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 11 | infinity | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 0.00034448 | -1.2838e-07 | 4.2197e-06 |
| 4 | 0 | -0.0005 |  |  |
| 6 | 0 | -0.00036281 | -1.9407e-05 |  |
| 9 | 0 | 0.0060287 | 0.0010162 | 2.2e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.70 | mm | 0.0188 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 7.00 | mm | 0.028 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 14.10 | mm | 0.0564 | printed | lens table of Embodiment 9 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.02 | mm | 0.0097 | printed | lens table of Embodiment 9 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.02 | mm | 0.00959 | printed | lens table of Embodiment 9 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.02 | mm | 0.0292 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the stop only in words, 0.2 in front of its surface 5. It is surface 5 here, so
  the later surfaces have a number that is higher by one than in the patent.
