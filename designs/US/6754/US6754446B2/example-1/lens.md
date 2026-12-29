# Zoom lens, 10 elements, 32.6 mm, f/3.6

- lens: US6754446B2/example-1
- source: US6754446B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.6
- f_number: 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging device and digital camera using the
imaging device". It has 10 elements and 4 aspheric surfaces. The focal length is 32.6 mm at f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.976 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 22.43 | 4.593 | air |  |
| 3 | infinity | 17.6 | 1.84666 / 23.82 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 38.72 | 4.273 | 1.4931 / 83.58 | element 2 |
| 6 | -39.273 | 0.1 | air |  |
| 7 | 19.687 | 3.169 | 1.48749 / 70.44 | element 3 |
| 8 | 97.433 | 14.933 | air |  |
| 9 | -401.97 | 0.8 | 1.805 / 40.97 | element 4 |
| 10 | 11.754 | 2.415 | air |  |
| 11 | -10.345 | 0.8 | 1.7545 / 51.57 | element 5, asphere |
| 12 | 8.268 | 2.183 | 1.84666 / 23.82 | element 6 |
| 13 | -128.925 | 0.5 | air | asphere |
| 14 | infinity | 1 | air | stop |
| 15 | 11.027 | 2.764 | 1.58144 / 40.89 | element 7 |
| 16 | -9.008 | 0.8 | 1.84666 / 23.82 | element 8 |
| 17 | -39.341 | 0.8 | air |  |
| 18 | 5.711 | 4.656 | 1.51823 / 58.9 | element 9 |
| 19 | -25.611 | 1.37 | air |  |
| 20 | -9.984 | 1 | 1.84666 / 23.82 | element 10, asphere |
| 21 | 52.924 | 5.238 | air | asphere |
| 22 | infinity | 1 | 1.84666 / 64.2 |  |
| 23 | infinity | 6.0427 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 3.1266911E-04 | -8.5896693E-06 | 4.397671E-07 | -1.1105729E-08 |
| 13 | 0 | 2.2986931E-04 | -7.4720324E-06 | 4.2427446E-07 | -1.1260356E-08 |
| 20 | 0 | -1.0354297E-03 | 6.5329318E-05 | -2.6241772E-06 | -8.7823013E-09 |
| 21 | 0 | 6.8501565E-04 | 1.0044586E-04 | -3.3745791E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.6 | mm | 0.13 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06754446-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 32.619. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The text prints the radius of surface 11 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
- Field: the plots of the patent are labelled up to this height.
