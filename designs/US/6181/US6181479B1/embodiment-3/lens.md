# Eyepiece, 6 elements, 27 mm, f/1.94

- lens: US6181479B1/embodiment-3
- source: US6181479B1
- example: Embodiment 3, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27
- f_number: 1.94
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Fuji Photo Optical Co., Ltd. from the patent "Eyepiece lens for a display image
observation device". It has 6 elements and one aspheric surface. The focal length is 27 mm at
f/1.94, with a half field of 20 degrees.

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
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 25.963 | air | pupil of the eye, stop |
| 2 | 25.5507 | 5.095 | 1.713 / 53.9 | element 1 |
| 3 | 60.9539 | 1.595 | air |  |
| 4 | 48.1229 | 3.454 | 1.5067 / 50.6 | element 2, asphere |
| 5 | 114.5217 | 3 | air |  |
| 6 | -107.9667 | 1.5 | 1.84666 / 23.8 | element 3 |
| 7 | 46.4779 | 6.608 | 1.713 / 53.9 | element 4 |
| 8 | -41.592 | 0.509 | air |  |
| 9 | 41.8755 | 6.036 | 1.713 / 53.9 | element 5 |
| 10 | -68.3444 | 1.5 | 1.84666 / 23.8 | element 6 |
| 11 | infinity | 13.796 | air |  |
| 12 | -40 | 0.014788 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -1.8887E-05 | 1.217837E-08 | -1.415869E-10 | 3.072742E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27 | mm | 0.108 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display. The last surface is the curved display.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
