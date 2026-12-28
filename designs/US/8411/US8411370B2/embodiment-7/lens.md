# Zoom lens, 12 elements, 4.8 to 85.53 mm, f/3.29 to 5.94

- lens: US8411370B2/embodiment-7
- source: US8411370B2
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 85.53
- f_number: 3.29 to 5.94
- half_field_deg: 40.55 to 2.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and 6 aspheric surfaces. The focal length is 4.8 to 85.53 mm at f/3.29 to 5.94, with a half
field of 40.55 to 2.56 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 3.29 | 40.55 | 0.351 | 18.242 | 5.629 | 2.838 | 4.77 |
| 2 | 17.7 | 4.2 | 12.23 | 15.075 | 6.477 | 2.362 | 7.908 | 9.39 |
| 3 | 85.53 | 5.94 | 2.56 | 27.079 | 0.45 | 0.5 | 23.001 | 3.986 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.343 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 32.65 | 4.669 | 1.497 / 81.608 | element 2 |
| 3 | -128.654 | 0.15 | air |  |
| 4 | 25.788 | 2.678 | 1.72916 / 54.674 | element 3 |
| 5 | 53.848 | d5 | air |  |
| 6 | 26.879 | 0.3 | 1.85135 / 40.105 | element 4, asphere |
| 7 | 5.762 | 3.078 | air | asphere |
| 8 | -23.746 | 0.45 | 1.7725 / 49.624 | element 5 |
| 9 | 11.24 | 0.25 | air |  |
| 10 | 8.739 | 1.769 | 1.94595 / 17.98 | element 6, asphere |
| 11 | 25.14 | d11 | air | asphere |
| 12 | infinity | 0 | air | stop in the patent, stop |
| 13 | 6.408 | 1.5 | 1.497 / 81.608 | element 7 |
| 14 | -52.628 | 1.2 | air |  |
| 15 | 10.821 | 1.686 | 1.80139 / 45.45 | element 8, asphere |
| 16 | -15.16 | 0.45 | 1.8061 / 33.269 | element 9 |
| 17 | 6.586 | d17 | air |  |
| 18 | 34.203 | 1 | 1.497 / 81.608 | element 10 |
| 19 | -34.203 | d19 | air |  |
| 20 | 15 | 1.97 | 1.77377 / 47.167 | element 11, asphere |
| 21 | -29.992 | 0.449 | 1.80518 / 25.456 | element 12 |
| 22 | 52.222 | d22 | air |  |
| 23 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.96214E-05 | -8.15292E-06 | 7.73064E-08 | 8.80942E-11 |
| 7 | 0 | -9.27232E-05 | -5.60063E-06 | 4.95224E-08 | -3.05057E-08 |
| 10 | -2.64849 | -1.64181E-04 | 1.85119E-05 | -7.79701E-07 | 0 |
| 11 | 0 | -5.14569E-04 | 2.00736E-05 | -1.00151E-06 | 7.73092E-09 |
| 15 | 0 | -5.16424E-04 | -1.04692E-05 | -4.58026E-07 | 0 |
| 20 | 0 | -1.68363E-05 | 1.38085E-06 | -1.98138E-08 | 2.19798E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 17.7 | mm | 0.0708 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 85.53 | mm | 0.342 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
