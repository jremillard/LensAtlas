# Zoom lens, 8 elements, 7 to 28 mm, f/2.8

- lens: US5157550A/embodiment-1
- source: US5157550A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 28
- f_number: 2.8
- half_field_deg: 31.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 8 elements
and 2 aspheric surfaces. The focal length is 7 to 28 mm at f/2.8, with a half field of 31.05
degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d11 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 2.8 | 31.05 | 26.678 | 0.804 | 0.8 | 13.292769 |
| 2 | 14 | 2.8 | 15.525 | 8.031 | 9.775 | 10.477 | 13.336291 |
| 3 | 28 | 2.8 | 31.05 | 0.504 | 0.502 | 27.276 | 13.512821 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.106 | 1.1017 | 1.6968 / 56.49 | element 1 |
| 2 | 11.4099 | 3.7939 | air | asphere |
| 3 | -51.8892 | 1.1034 | 1.6968 / 56.49 | element 2 |
| 4 | -820.0071 | 0.7349 | air |  |
| 5 | -3281.9987 | 1.8017 | air |  |
| 6 | -50.214 | d6 | air |  |
| 7 | 48.7137 | 2.1621 | 1.72916 / 54.68 | element 3 |
| 8 | -75.4351 | d8 | air |  |
| 9 | 25.3157 | 1 | 1.80518 / 25.43 | element 4 |
| 10 | 12.8889 | 5.2047 | 1.6968 / 56.49 | element 5 |
| 11 | -57.1774 | d11 | air |  |
| 12 | infinity | 1.6094 | air | stop |
| 13 | -5.4284 | 1.3157 | 1.72916 / 54.68 | element 6 |
| 14 | -6.3605 | 3.4949 | air |  |
| 15 | 13.6586 | 0.8002 | 1.7847 / 26.22 | element 7, asphere |
| 16 | 5.9188 | 0.9758 | air |  |
| 17 | 10.3754 | 3.5289 | 1.7725 / 49.66 | element 8 |
| 18 | -28.7996 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -4.281E-05 | -1.9924E-07 | -3.8654E-09 |
| 15 | 0 | 3.9447E-04 | 5.554E-06 | 2.4268E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 31.05 deg, position 1 | 4 | mm | 0.08 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 4.17899). The
  patent means something else, or the number was misread.
- Misprint corrected: the radius of surface 3 is printed as -21.8892 and taken as -51.8892. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
