# Zoom lens, 7 elements, 6.41 to 17.93 mm, f/3.6 to 5.47

- lens: US7061688B2/embodiment-2
- source: US7061688B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.41 to 17.93
- f_number: 3.6 to 5.47
- half_field_deg: 38.3 to 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens with a vibration-proof function". It
has 7 elements and 4 aspheric surfaces. The focal length is 6.41 to 17.93 mm at f/3.6 to 5.47, with
a half field of 38.3 to 15.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 6.41 | 3.6 | 38.3 | 22.62 | 14.09 | 0.001182 |
| 2 | 17.93 | 5.47 | 15.1 | 3.2 | 28.06 | -0.002572 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.916 | 1 | 1.8348 / 42.7 | element 1 |
| 2 | 7.69 | 2.85 | air |  |
| 3 | 9.91 | 1.2 | 1.8061 / 40.7 | element 2, asphere |
| 4 | 5.12 | 3.35 | air | asphere |
| 5 | 11.853 | 2.41 | 1.92285 / 20.9 | element 3 |
| 6 | 20.858 | d6 | air |  |
| 7 | infinity | 0.6 | air | stop |
| 8 | 7.533 | 2.55 | 1.62299 / 58.1 | element 4 |
| 9 | -59.09 | 2.19 | air |  |
| 10 | -12.361 | 1 | 1.85 / 32.4 | element 5 |
| 11 | 10.004 | 0.2 | air |  |
| 12 | 7.55 | 3.75 | 1.5225 / 62.2 | element 6, asphere |
| 13 | -22.592 | 0.3 | air | asphere |
| 14 | 33.309 | 2.18 | 1.51823 / 58.9 | element 7 |
| 15 | -29.43 | d15 | air |  |
| 16 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -7.43837 | -2.08844E-04 | 1.00524E-05 | -1.54069E-07 | 1.09167E-09 |
| 4 | -2.62021 | 2.9275E-04 | 2.10973E-06 | -3.31974E-08 | -5.75841E-10 |
| 12 | -1.79753 | 3.80714E-04 | 1.63194E-05 | -8.20778E-08 | -2.33197E-09 |
| 13 | -2.14113 | 5.99438E-04 | 1.52532E-05 | 7.96453E-07 | 1.40396E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.41 | mm | 0.0256 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 17.93 | mm | 0.0717 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
