# Projection lens, 7 elements, 260.076 mm, f/1.45

- lens: US4792218A/embodiment-1
- source: US4792218A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 260.076
- f_number: 1.45
- half_field_deg: 24.6
- wavelength_um: 0.5461
- reading: program
- magnification: -0.055556

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens for
high definition TV". It has 7 elements and 3 aspheric surfaces. The focal length is 260.076 mm at
f/1.45, with a half field of 24.6 degrees, at a magnification of -0.05555555555555555.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5098.830948 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 304.091 | 17.5 | 1.59143 / 61.25 | element 1 |
| 2 | 2791.969 | 1 | air |  |
| 3 | 172.476 | 23.5 | 1.68082 / 55.52 | element 2 |
| 4 | 638.51 | 23.76 | air |  |
| 5 | -1583.198 | 8.5 | 1.76168 / 27.53 | element 3 |
| 6 | 184.524 | 59.22 | air |  |
| 7 | 261.306 | 17.5 | 1.59143 / 61.25 | element 4 |
| 8 | -974.879 | 59.53 | air |  |
| 9 | 302.376 | 29.5 | 1.49383 / 57.7 | element 5, asphere |
| 10 | -753.19 | 83.65 | air | asphere |
| 11 | -100.754 | 5 | 1.49383 / 57.7 | element 6, asphere, conic |
| 12 | infinity | 23.83 | 1.4 / 50.7 |  |
| 13 | infinity | 16 | 1.54 / 50.7 | element 7 |
| 14 | 4000 | 0.824034 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | 0.119206 | 0 | 0 |
| 10 | -21.6641 | 0 | 0 |
| 11 | -0.591635 | -2.64843E-08 | 5.16019E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 260.076 | mm | 1.04 | printed | lens table of Embodiment 1 in text.md |
| f_element4 | focal length of element 4 in air |  | 350.273 | mm | 2.8 | printed | lens table of Embodiment 1 in text.md |
| f_element5 | focal length of element 5 in air |  | 440.981 | mm | 3.53 | printed | lens table of Embodiment 1 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.055556 |  | 0.000556 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object is the screen. Its distance is not printed; it is calculated from the magnification of
  -18 from the tube to the screen. The image then falls near surface 14, where the picture on the
  tube is.
- Index: The text says that the refractive index is at the e line.
