# Zoom lens, 11 elements, 5.33 to 53.24 mm, f/3.33 to 5.8

- lens: US7336426B2/example-3
- source: US7336426B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.33 to 53.24
- f_number: 3.33 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Image pickup optical system and image
pickup apparatus". It has 11 elements and 4 aspheric surfaces. The focal length is 5.33 to 53.24 mm
at f/3.33 to 5.8. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d18 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.33 | 3.33 | not given | 0.7 | 18.878 | 2.279 | 6.978 | 1.733 | 1.189513 |
| 2 | 16.84 | 4.2 | not given | 14.442 | 6.223 | 7.995 | 4.342 | 4.369 | 1.192771 |
| 3 | 53.24 | 5.8 | not given | 25.764 | 0.866 | 16.242 | 5.424 | 3.289 | 1.188237 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.512 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 19.079 | 0.33 | air |  |
| 3 | 19.677 | 3.61 | 1.72916 / 54.67 | element 2 |
| 4 | 273.735 | d4 | air |  |
| 5 | 22.255 | 0.7 | 1.883 / 40.8 | element 3 |
| 6 | 5.836 | 3.99 | air |  |
| 7 | -17.56 | 0.7 | 1.497 / 81.61 | element 4 |
| 8 | 13.717 | 0.1 | air |  |
| 9 | 10.137 | 1.56 | 1.92286 / 20.88 | element 5 |
| 10 | 20.31 | d10 | air |  |
| 11 | infinity | 0.8 | air | stop |
| 12 | 6.673 | 1.44 | 1.72825 / 28.32 | element 6 |
| 13 | 17.025 | 0.59 | air |  |
| 14 | 15.853 | 0.7 | 1.80518 / 25.46 | element 7 |
| 15 | 4.376 | 1.95 | 1.62041 / 60.34 | element 8 |
| 16 | -80.486 | 0.1 | air |  |
| 17 | 7.085 | 1 | 1.53048 / 55.72 | element 9, asphere |
| 18 | 7.049 | d18 | air | asphere |
| 19 | 128.215 | 1 | 1.607 / 27 | element 10 |
| 20 | 14.995 | d20 | air | asphere |
| 21 | 8.031 | 2.01 | 1.53048 / 55.72 | element 11 |
| 22 | 38.093 | d22 | air | asphere |
| 23 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -2.0145827E-04 | -5.0685862E-05 | -3.9252682E-06 | -5.2465031E-08 |
| 18 | 0 | 7.3453181E-04 | -4.1199495E-05 | -5.3825216E-06 | 4.442361E-09 |
| 20 | 0 | -3.5187027E-05 | 9.2366712E-06 | -1.025373E-06 | 4.2962884E-08 |
| 22 | 0 | 2.1467362E-04 | -4.9782625E-07 | 9.8034716E-08 | -4.9476757E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.33 | mm | 0.0213 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 16.84 | mm | 0.0674 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 53.24 | mm | 0.213 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
