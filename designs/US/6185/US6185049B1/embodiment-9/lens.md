# Zoom lens, 5 elements, 23.18 to 65.14 mm, f/5.9 to 11.5

- lens: US6185049B1/embodiment-9
- source: US6185049B1
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.18 to 65.14
- f_number: 5.9 to 11.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 23.18 to 65.14 mm at f/5.9 to 11.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 23.18 | 5.9 | not given | 1.936 | 8.848 | 7.285083 |
| 2 | 43.43 | 9 | not given | 7.143 | 3.642 | 24.208777 |
| 3 | 65.14 | 11.5 | not given | 9.441 | 1.343 | 41.970836 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -80.598 | 0.95 | 1.84666 / 23.83 | element 1 |
| 2 | 133.366 | 0.1 | air |  |
| 3 | 10.575 | 1.997 | 1.522 / 52.2 | element 2 |
| 4 | 44.062 | d4 | air |  |
| 5 | infinity | 1.1 | air | stop |
| 6 | 46.512 | 1.025 | 1.522 / 52.2 | element 3, asphere |
| 7 | 25.475 | 1.417 | air | asphere |
| 8 | -10 | 2.2 | 1.6779 / 55.52 | element 4 |
| 9 | -5.73 | d9 | air |  |
| 10 | -11.959 | 1.2 | 1.522 / 52.2 | element 5, asphere |
| 11 | 31.186 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -6.4839576E-04 | -2.2270957E-04 | 2.5428546E-05 | -5.8437088E-06 | 5.9325118E-07 | 0 | 0 |
| 7 | 0 | 8.206216E-04 | -2.1306577E-04 | 7.583238E-06 | 1.3493144E-06 | -1.6414559E-07 | 0 | 0 |
| 10 | -2.6104 | -4.308121E-04 | 7.9029598E-06 | -3.6215925E-07 | 2.4584758E-08 | -8.8575696E-10 | 1.4758413E-11 | -9.1867045E-14 |
| 11 | 0 | -3.4124342E-04 | 3.5900227E-06 | 6.1282637E-08 | -2.8544235E-09 | 4.0215487E-11 | -2.4978989E-13 | 5.702073E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.18 | mm | 0.0927 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 43.43 | mm | 0.174 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 65.14 | mm | 0.261 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 10 is printed as 11.959 and taken as -11.959. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
