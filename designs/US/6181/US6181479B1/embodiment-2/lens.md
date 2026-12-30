# Eyepiece, 6 elements, 25.03 mm, f/1.79

- lens: US6181479B1/embodiment-2
- source: US6181479B1
- example: Embodiment 2, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.03
- f_number: 1.79
- half_field_deg: 21.5
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Fuji Photo Optical Co., Ltd. from the patent "Eyepiece lens for a display image
observation device". It has 6 elements and one aspheric surface. The focal length is 25.03 mm at
f/1.79, with a half field of 21.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 25 | air | pupil of the eye, stop |
| 2 | 22.5279 | 4.487 | 1.713 / 53.9 | element 1 |
| 3 | 36.0209 | 1.066 | air |  |
| 4 | 25.9026 | 4.11 | 1.49023 / 57.5 | element 2, asphere |
| 5 | 87.0748 | 1.708 | air |  |
| 6 | 272.3953 | 1.5 | 1.84666 / 23.8 | element 3 |
| 7 | 28.6153 | 9.495 | 1.6228 / 56.9 | element 4 |
| 8 | -32.1562 | 0.3 | air |  |
| 9 | 52.9744 | 3.996 | 1.713 / 53.9 | element 5 |
| 10 | -121.546 | 1.5 | air |  |
| 11 | -50 | 1.5 | 1.84666 / 23.8 | element 6 |
| 12 | -200 | 10.24 | air |  |
| 13 | -32 | 0.016222 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.994343E-05 | -1.955347E-09 | -2.219328E-10 | 3.995139E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.03 | mm | 0.1 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display. The last surface is the curved display.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
