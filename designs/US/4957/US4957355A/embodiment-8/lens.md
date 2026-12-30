# Camera lens, 12 elements, 20.399 mm, f/2.85

- lens: US4957355A/embodiment-8
- source: US4957355A
- example: Embodiment 8, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 20.399
- f_number: 2.85
- half_field_deg: 47
- magnification: -0.093
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikor Corp. from the patent "Retrofocus type lens system". It has 12 elements and
one aspheric surface. The focal length is 20.399 mm at f/2.85, with a half field of 47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 0.65 behind surface 13, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | F-number | half field (deg) | d18 | d21 |
|---|---|---|---|---|---|---|
| 1 | infinity | 20.399 | 2.85 | 47 | 3.5 | 37.896 |
| 2 | 203.926 | not given | not given | not given | 1.3 | 40.095 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.812 | 6.5 | 1.49782 / 82.6 | element 1 |
| 2 | 90.75 | 0.1 | air |  |
| 3 | 26.141 | 1 | 1.79504 / 28.6 | element 2 |
| 4 | 11.2 | 5 | air |  |
| 5 | 24.099 | 1 | 1.67025 / 57.6 | element 3 |
| 6 | 9.688 | 4.5 | air |  |
| 7 | -623.994 | 1 | 1.7481 / 52.3 | element 4 |
| 8 | 14.282 | 8 | 1.6727 / 32.2 | element 5 |
| 9 | -41.455 | 0.1 | air |  |
| 10 | 38.129 | 3.5 | 1.69911 / 27.8 | element 6 |
| 11 | 262.071 | 1.1 | air |  |
| 12 | -27.367 | 3.4 | 1.59507 / 35.5 | element 7 |
| 13 | -16.025 | 2.75 | air |  |
| 14 | -90.562 | 3.75 | 1.78797 / 47.5 | element 8 |
| 15 | -28.133 | 1.2 | 1.7847 / 26.1 | element 9 |
| 16 | 65.224 | 1.05 | air |  |
| 17 | -428.801 | 3.2 | 1.50137 / 56.6 | element 10 |
| 18 | -20.385 | d18 | air |  |
| 19 | -150.791 | 5 | 1.62041 / 60.1 | element 11, asphere |
| 20 | -13.658 | 1.6 | 1.73046 / 25.5 | element 12 |
| 21 | -25.895 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | -1.09E-05 | 6.489E-09 | -3.739E-10 | 1.233E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.399 | mm | 0.0816 | printed | lens table of Embodiment 8 in text.md |
| bf_1 | paraxial image distance from the last surface | position 1 | 37.896 | mm | 0.152 | printed | lens table of Embodiment 8 in text.md |
| bf_2 | paraxial image distance from the last surface | position 2 | 40.095 | mm | 0.16 | printed | lens table of Embodiment 8 in text.md |
| magnification_2 | magnification | position 2 | -0.093 |  | 0.002 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text gives an angle of view of 94 degrees for this embodiment.
- Object distance at position 2: calculated from the printed magnification. The patent calls this
  setting R = 300, the distance from the object to the image in mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.