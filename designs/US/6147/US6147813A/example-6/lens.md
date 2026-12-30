# Zoom lens, 3 elements, 28 to 52.64 mm, f/6.73 to 12.66

- lens: US6147813A/example-6
- source: US6147813A
- example: Example 6 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 52.64
- f_number: 6.73 to 12.66
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens". It has 3 elements and 3
aspheric surfaces. The focal length is 28 to 52.64 mm at f/6.73 to 12.66. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: not given. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d6 |
|---|---|---|---|---|
| 1 | 28 | 6.73 | 21.2939 | 5.149994 |
| 2 | 39.2 | 9.42 | 14.9301 | 18.32179 |
| 3 | 52.64 | 12.66 | 10.8678 | 34.12907 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.6222 | 1.94774 | 1.749145 / 34.5966 | element 1, asphere |
| 2 | 61.8776 | 0.449494 | air |  |
| 3 | 47.4541 | 3 | 1.55994 / 60.8504 | element 2, asphere |
| 4 | -7.9449 | d4 | air |  |
| 5 | -12.7133 | 1 | 1.487 / 70.4 | element 3, asphere |
| 6 | -361.145 | d6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -15.16338 | -1.02141E-03 | 9.15998E-06 | -9.12082E-07 | 3.75789E-08 |
| 3 | 119.9333 | 3.33329E-04 | -2.00134E-05 | 1.10457E-06 | -1.10016E-07 |
| 5 | 0.056179 | -2.09348E-05 | -4.74971E-07 | 1.08695E-08 | -3.66632E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 39.2 | mm | 0.157 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 52.64 | mm | 0.211 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the middle focal length is printed as 34.20 and taken as 39.2, which follows
  from the printed space d4 exactly; it is 1.4 times the short one, like the other examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
