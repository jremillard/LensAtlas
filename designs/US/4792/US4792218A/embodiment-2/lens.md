# Projection lens, 7 elements, 259.729 mm, f/1.45

- lens: US4792218A/embodiment-2
- source: US4792218A
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 259.729
- f_number: 1.45
- half_field_deg: 25
- wavelength_um: 0.5461
- reading: program
- magnification: -0.05

## Description

A projection lens by Matsushita Electric Industrial Co., Ltd. from the patent "Projection lens for
high definition TV". It has 7 elements and 3 aspheric surfaces. The focal length is 259.729 mm at
f/1.45, with a half field of 25 degrees, at a magnification of -0.05.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5615.050603 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 304.403 | 18 | 1.59143 / 61.25 | element 1 |
| 2 | 3129.676 | 1 | air |  |
| 3 | 173.581 | 24 | 1.68082 / 55.52 | element 2 |
| 4 | 666.633 | 22.05 | air |  |
| 5 | -1577.059 | 9 | 1.76168 / 27.53 | element 3 |
| 6 | 184.935 | 56.84 | air |  |
| 7 | 314.512 | 15 | 1.68082 / 55.52 | element 4 |
| 8 | -1231.735 | 67.33 | air |  |
| 9 | 280.976 | 33.5 | 1.49383 / 57.7 | element 5, asphere |
| 10 | -614.804 | 78.35 | air | asphere |
| 11 | -96.269 | 5 | 1.49383 / 57.7 | element 6, asphere, conic |
| 12 | infinity | 22.27 | 1.4 / 50.7 |  |
| 13 | infinity | 16 | 1.54 / 50.7 | element 7 |
| 14 | 4000 | 0.697663 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | 0.703666 | 0 | 0 |
| 10 | -5.60962 | 0 | 0 |
| 11 | -0.8984 | -2.09391E-08 | 3.26864E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 259.729 | mm | 1.04 | printed | lens table of Embodiment 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 369.449 | mm | 2.96 | printed | lens table of Embodiment 2 in text.md |
| f_element5 | focal length of element 5 in air |  | 395.394 | mm | 3.16 | printed | lens table of Embodiment 2 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.05 |  | 0.005 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object is the screen. Its distance is not printed; it is calculated from the magnification of
  -20 from the tube to the screen. The image then falls near surface 14, where the picture on the
  tube is.
- Index: The text says that the refractive index is at the e line.
