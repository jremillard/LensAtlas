# Zoom projection lens, 13 elements, 1 to 1.6 mm, f/1.7 to 1.9

- lens: US7233447B2/embodiment-2
- source: US7233447B2
- example: Embodiment 2, in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.6
- f_number: 1.7 to 1.9
- half_field_deg: 37.9 to 25.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom projection lens by Fujinon Corporation from the patent "Zoom lens and projection display
device which uses same". It has 13 elements and 2 aspheric surfaces. The focal length is 1 to 1.6 mm
at f/1.7 to 1.9, with a half field of 37.9 to 25.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d13 | d15 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.7 | 37.9 | 1.092 | 0.842 | 0.259 | 0.129 | 0.013 | -0.021578 |
| 2 | 1.6 | 1.9 | 25.1 | 0.328 | 0.125 | 0.177 | 0.973 | 0.73 | -0.02148 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.13 | 0.219 | 1.48749 / 70.2 | element 1 |
| 2 | 2.143 | 0.313 | air |  |
| 3 | 1.683 | 0.125 | 1.53039 / 55.2 | element 2, asphere |
| 4 | 1.012 | 1.702 | air | asphere |
| 5 | -2.922 | 0.097 | 1.497 / 81.6 | element 3 |
| 6 | 2.922 | d6 | air |  |
| 7 | 7.67 | 0.277 | 1.83481 / 42.7 | element 4 |
| 8 | -7.67 | 0.013 | air |  |
| 9 | 4.683 | 0.313 | 1.84666 / 23.8 | element 5 |
| 10 | 26.011 | d10 | air |  |
| 11 | 3.426 | 0.431 | 1.51823 / 59 | element 6 |
| 12 | -2.741 | 0.088 | 1.84666 / 23.8 | element 7 |
| 13 | 31.2 | d13 | air |  |
| 14 | 4.833 | 0.313 | 1.68893 / 31.1 | element 8 |
| 15 | -4.208 | d15 | air |  |
| 16 | 1.859 | 0.082 | 1.68893 / 31.1 | element 9 |
| 17 | 1.205 | 0.619 | air |  |
| 18 | -1.021 | 0.081 | 1.84666 / 23.8 | element 10 |
| 19 | 3.467 | 0.501 | 1.58913 / 61.2 | element 11 |
| 20 | -1.435 | 0.013 | air |  |
| 21 | 8.723 | 0.444 | 1.72916 / 54.7 | element 12 |
| 22 | -2.308 | d22 | air |  |
| 23 | 5.418 | 0.292 | 1.84666 / 23.8 | element 13 |
| 24 | -11.583 | 0.712 | air |  |
| 25 | infinity | 1.712 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.766 | -9.772E-02 | 4.096E-02 | -6.739E-03 | 4.924E-04 |
| 4 | -1.058 | -6.427E-02 | 1.758E-02 | 1.408E-02 | -2.787E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 1.6 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text says that the stop is between the third and the fourth lens group. The table does not give
  its place.
