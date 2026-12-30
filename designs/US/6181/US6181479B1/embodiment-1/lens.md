# Eyepiece, 6 elements, 25.02 mm, f/1.79

- lens: US6181479B1/embodiment-1
- source: US6181479B1
- example: Embodiment 1, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25.02
- f_number: 1.79
- half_field_deg: 20.9
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Fuji Photo Optical Co., Ltd. from the patent "Eyepiece lens for a display image
observation device". It has 6 elements and one aspheric surface. The focal length is 25.02 mm at
f/1.79, with a half field of 20.9 degrees.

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
- Half field: 20.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 25 | air | pupil of the eye, stop |
| 2 | 21.5757 | 6.4 | 1.713 / 53.9 | element 1 |
| 3 | 63.505 | 0.74 | air |  |
| 4 | 30.731 | 3 | 1.49023 / 57.5 | element 2, asphere |
| 5 | 53.9341 | 2.36 | air |  |
| 6 | 157.6196 | 1.8 | 1.84666 / 23.8 | element 3 |
| 7 | 23.3182 | 1.44 | air |  |
| 8 | 33.4705 | 7.1 | 1.713 / 53.9 | element 4 |
| 9 | -34.03 | 0.3 | air |  |
| 10 | 72.0373 | 4.3 | 1.713 / 53.9 | element 5 |
| 11 | -69.2233 | 1.5 | 1.84666 / 23.8 | element 6 |
| 12 | -2338.7947 | 10.7 | air |  |
| 13 | -40 | 0.020357 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -3.450584E-05 | -1.803346E-08 | -8.317521E-11 | 4.066094E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.02 | mm | 0.1 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the display. The last surface is the curved display.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
