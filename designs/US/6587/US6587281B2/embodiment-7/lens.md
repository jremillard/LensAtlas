# Zoom lens, 10 elements, 5.906 to 60.14 mm, f/2.8 to 4.3

- lens: US6587281B2/embodiment-7
- source: US6587281B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.906 to 60.14
- f_number: 2.8 to 4.3
- half_field_deg: 30.3 to 3.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom image pickup optical system". It has
10 elements and 4 aspheric surfaces. The focal length is 5.906 to 60.14 mm at f/2.8 to 4.3, with a
half field of 30.3 to 3.11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.906 | 2.8 | 30.3 | 0.9 | 23.06 | 5.47 | 4.46 | 7.83 |
| 2 | 16.803 | 3.26 | not given | 12.88 | 11.04 | 2.54 | 5.82 | 9.4 |
| 3 | 60.14 | 4.3 | 3.11 | 21.71 | 2.3 | 0.68 | 14.69 | 2.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.689 | 1.42 | 1.84666 / 23.78 | element 1 |
| 2 | 25.256 | 5.47 | 1.6516 / 58.55 | element 2 |
| 3 | 249.304 | 0.09 | air |  |
| 4 | 29.23 | 3.19 | 1.6968 / 55.53 | element 3 |
| 5 | 91.595 | d5 | air |  |
| 6 | 51.908 | 0.95 | 1.816 / 46.62 | element 4 |
| 7 | 7.663 | 5.02 | air |  |
| 8 | -23.041 | 0.73 | 1.51742 / 52.43 | element 5 |
| 9 | 10.929 | 2.74 | 1.84666 / 23.78 | element 6 |
| 10 | 53.992 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 8.014 | 3.17 | 1.6935 / 53.2 | element 7, asphere |
| 13 | -23.3 | 0.1 | air | asphere |
| 14 | 16.827 | 0.77 | 1.84666 / 23.78 | element 8 |
| 15 | 6.933 | d15 | air |  |
| 16 | -7.127 | 0.9 | 1.80518 / 25.42 | element 9 |
| 17 | -14.05 | 0.1 | air |  |
| 18 | 30.417 | 2.76 | 1.6935 / 53.2 | element 10, asphere |
| 19 | -10.866 | d19 | air | asphere |
| 20 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0.454 | -3.06324E-04 | -2.61787E-06 | -1.65182E-07 |
| 13 | 18.609 | 3.84567E-04 | -2.87601E-08 | 1.93141E-07 |
| 18 | 1.557 | 1.01895E-04 | 0 | 0 |
| 19 | 1.097 | 3.00733E-04 | 7.17409E-06 | -1.31885E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.906 | mm | 0.0236 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 16.803 | mm | 0.0672 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 60.14 | mm | 0.241 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
