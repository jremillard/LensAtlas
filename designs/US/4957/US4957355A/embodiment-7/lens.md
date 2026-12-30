# Camera lens, 11 elements, 18.435 mm, f/3.52

- lens: US4957355A/embodiment-7
- source: US4957355A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 18.435
- f_number: 3.52
- half_field_deg: 50
- magnification: -0.084
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikor Corp. from the patent "Retrofocus type lens system". It has 11 elements and
one aspheric surface. The focal length is 18.435 mm at f/3.52, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 0.5 behind surface 11, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d16 | d19 |
|---|---|---|---|---|---|---|
| 1 | infinity | 18.435 | 3.52 | 50 | 3.467 | 37.958 |
| 2 | 204.265 | not given | not given | not given | 1.92 | 39.505 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.376 | 1.6 | 1.79668 / 45.4 | element 1 |
| 2 | 23.866 | 4.3 | air |  |
| 3 | 30.826 | 7.2 | 1.6516 / 58.5 | element 2 |
| 4 | 149.984 | 0.1 | air |  |
| 5 | 18.801 | 1 | 1.79668 / 45.4 | element 3 |
| 6 | 10.219 | 4.7 | air |  |
| 7 | 28.207 | 1 | 1.62041 / 60.1 | element 4 |
| 8 | 12.302 | 2.5 | air |  |
| 9 | 105.563 | 1.2 | 1.62041 / 60.1 | element 5 |
| 10 | 19.563 | 11.8 | 1.69911 / 27.8 | element 6 |
| 11 | -22.773 | 2 | air |  |
| 12 | -23.365 | 4.5 | 1.64831 / 33.7 | element 7 |
| 13 | -17.244 | 1.2 | 1.86074 / 23 | element 8 |
| 14 | 90.144 | 0.4 | air |  |
| 15 | 96.165 | 3 | 1.66755 / 42 | element 9 |
| 16 | -19.675 | d16 | air |  |
| 17 | -58.405 | 5.2 | 1.59319 / 67.9 | element 10, asphere |
| 18 | -11.825 | 1.4 | 1.86074 / 23 | element 11 |
| 19 | -14.529 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -4.541E-05 | -1.53E-07 | 2.059E-09 | -1.569E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.435 | mm | 0.0737 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial image distance from the last surface | position 1 | 37.958 | mm | 0.152 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial image distance from the last surface | position 2 | 39.505 | mm | 0.158 | printed | lens table of Embodiment 7 in text.md |
| magnification_2 | magnification | position 2 | -0.084 |  | 0.002 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives an angle of view of 100 degrees for this embodiment.
- Object distance at position 2: calculated from the printed magnification. The patent calls this
  setting R = 300, the distance from the object to the image in mm. The magnification is printed
  without its sign.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.