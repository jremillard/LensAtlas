# Zoom lens, 10 elements, 8.1 to 28.75 mm, f/2.5 to 4.5

- lens: US6580565B2/embodiment-3
- source: US6580565B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.1 to 28.75
- f_number: 2.5 to 4.5
- half_field_deg: 31.9 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 10 elements and 2
aspheric surfaces. The focal length is 8.1 to 28.75 mm at f/2.5 to 4.5, with a half field of 31.9 to
9.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d8 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 8.1 | 2.5 | 31.9 | 2 | 19.64 | 2.83 | 1.987986 |
| 2 | 18.4 | 3.3 | 14.2 | 8.49 | 6.47 | 10.23 | 1.976468 |
| 3 | 28.75 | 4.5 | 9.4 | 9.92 | 1.55 | 18.02 | 1.951627 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.606 | 3.49 | 1.48749 / 70.2 | element 1 |
| 2 | -60.411 | d2 | air |  |
| 3 | -52.275 | 1 | 1.83481 / 42.7 | element 2 |
| 4 | 11.056 | 2.23 | air |  |
| 5 | -25.361 | 1 | 1.83481 / 42.7 | element 3 |
| 6 | 72.689 | 2.78 | air |  |
| 7 | 34.413 | 2.04 | 1.80518 / 25.4 | element 4 |
| 8 | -44.443 | d8 | air |  |
| 9 | infinity | 0.93 | air | stop |
| 10 | 14.353 | 2.05 | 1.6968 / 55.5 | element 5 |
| 11 | -122.498 | 0.1 | air |  |
| 12 | 10.626 | 2.7 | 1.60311 / 60.7 | element 6 |
| 13 | -43.93 | 3.55 | 1.80518 / 25.4 | element 7 |
| 14 | 11.568 | 2.97 | air |  |
| 15 | 13.464 | 2.05 | 1.58913 / 61.2 | element 8, asphere |
| 16 | -414 | 1 | 1.61772 / 49.8 | element 9 |
| 17 | 8.834 | d17 | air |  |
| 18 | 20.393 | 2.4 | 1.58913 / 61.2 | element 10, asphere |
| 19 | -36.803 | 1.81 | air |  |
| 20 | infinity | 2 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | -5.2491E-04 | -8.7439E-06 | -4.0277E-08 |
| 18 | 0 | 5.9492E-05 | -2.9752E-07 | 7.1328E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 18.4 | mm | 0.0736 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 28.75 | mm | 0.115 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.93 mm in front of surface 9 of the patent. It has its own row here,
  surface 9, and the numbers of the surfaces behind it are one higher than in the patent. The space
  in front of it, d8, is 0.93 mm shorter than printed.
