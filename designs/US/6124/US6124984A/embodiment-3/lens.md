# Zoom lens, 8 elements, 1 to 3 mm, f/2.31 to 3.6

- lens: US6124984A/embodiment-3
- source: US6124984A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 2.31 to 3.6
- half_field_deg: 31.15 to 10.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical zoom lens system".
It has 8 elements and 2 aspheric surfaces. The focal length is 1 to 3 mm at f/2.31 to 3.6, with a
half field of 31.15 to 10.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.313 | 31.15 | 2.97523 | 0.45285 | 0.386283 |
| 2 | 1.714 | 2.778 | 18.42 | 1.29429 | 1.37786 | 0.386294 |
| 3 | 3 | 3.601 | 10.45 | 0.28571 | 3.04289 | 0.386332 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.3774 | 0.1857 | 1.90265 / 35.72 | element 1 |
| 2 | 1.4641 | 0.4286 | air |  |
| 3 | -5.5518 | 0.1571 | 1.51454 / 54.55 | element 2 |
| 4 | 1.4586 | 0.45 | 1.86074 / 23.01 | element 3 |
| 5 | 4.2009 | d5 | air |  |
| 6 | infinity | 0.1429 | air | stop |
| 7 | 2.1779 | 0.3357 | 1.90265 / 35.72 | element 4 |
| 8 | 69.3972 | 0.1571 | air |  |
| 9 | 1.6061 | 0.4357 | 1.66755 / 41.96 | element 5 |
| 10 | -2.14 | 0.3214 | 1.86074 / 23.01 | element 6 |
| 11 | 1.2866 | 0.8 | air |  |
| 12 | 2.058 | 0.3929 | 1.79668 / 45.37 | element 7, asphere |
| 13 | 23.2383 | d13 | air |  |
| 14 | 10.5637 | 0.3071 | 1.79668 / 45.37 | element 8 |
| 15 | -8.8275 | 0.1429 | air | asphere |
| 16 | infinity | 0.5471 | 1.5168 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -2.44429E-02 | 1.37675E-03 | -9.74011E-04 |
| 15 | 0 | 6.42818E-02 | -3.89958E-03 | 1.21589E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.386 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 1.714 | mm | 0.00686 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.386 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.386 | mm | 0.006 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
