# Eyepiece, 6 elements, 27.01 mm, f/1.93

- lens: US6181479B1/embodiment-4
- source: US6181479B1
- example: Embodiment 4, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.01
- f_number: 1.93
- half_field_deg: 19.9
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Fuji Photo Optical Co., Ltd. from the patent "Eyepiece lens for a display image
observation device". It has 6 elements and 2 aspheric surfaces. The focal length is 27.01 mm at
f/1.93, with a half field of 19.9 degrees.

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
- Half field: 19.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 25 | air | pupil of the eye, stop |
| 2 | 21.2823 | 4.6 | 1.713 / 53.9 | element 1, asphere |
| 3 | 34.8121 | 0.3 | air |  |
| 4 | 20.7282 | 4.6 | 1.49023 / 57.5 | element 2, asphere |
| 5 | 36.6496 | 2.08 | air |  |
| 6 | 49.0229 | 1.5 | 1.84666 / 23.8 | element 3 |
| 7 | 18.7354 | 2.45 | air |  |
| 8 | 32.3292 | 4.6 | 1.713 / 53.9 | element 4 |
| 9 | infinity | 0.3 | air |  |
| 10 | 24.3985 | 7 | 1.713 / 53.9 | element 5 |
| 11 | -60.6419 | 1.5 | 1.84666 / 23.8 | element 6 |
| 12 | 182.1882 | 11.679 | air |  |
| 13 | -40 | 0.01559 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.056292E-07 | -7.819249E-11 | -1.051185E-13 | -1.01476E-16 |
| 4 | 0 | -1.449433E-05 | -5.846082E-09 | -9.769024E-11 | -9.624148E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.01 | mm | 0.108 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display. The last surface is the curved display.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
