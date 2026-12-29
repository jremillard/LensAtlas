# Zoom lens, 12 elements, 9 mm, f/2

- lens: US5719708A/embodiment-9
- source: US5719708A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9
- f_number: 2
- half_field_deg: 25.42
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements and
2 aspheric surfaces. The focal length is 9 mm at f/2, with a half field of 25.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.42 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.6954 | 1.8 | 1.85504 / 23.78 | element 1 |
| 2 | 42.2084 | 5.5 | 1.57098 / 71.3 | element 2 |
| 3 | -280.6037 | 0.1 | air |  |
| 4 | 34.9796 | 3.8403 | 1.49845 / 81.61 | element 3 |
| 5 | 84.5985 | 1.5 | air |  |
| 6 | 248.166 | 1 | 1.57098 / 71.3 | element 4 |
| 7 | 13.0068 | 7.4745 | air |  |
| 8 | -20.2922 | 1 | 1.62032 / 63.39 | element 5 |
| 9 | 22.8649 | 0.2 | air |  |
| 10 | 20.8259 | 2.8 | 1.84281 / 21 | element 6 |
| 11 | 54.3326 | 32.6041 | air |  |
| 12 | infinity | 1.1 | air | stop |
| 13 | 17.7996 | 5.4995 | 1.57098 / 71.3 | element 7, asphere |
| 14 | -49.6021 | 0.6 | air |  |
| 15 | 169.8839 | 0.9 | 1.65258 / 31.23 | element 8 |
| 16 | 31.3011 | 14.1731 | air |  |
| 17 | 22.1068 | 3.2 | 1.65425 / 58.52 | element 9, asphere |
| 18 | -73.274 | 1 | air |  |
| 19 | -1818.4423 | 1 | 1.74706 / 27.79 | element 10 |
| 20 | 27.5781 | 0.5 | air |  |
| 21 | 21.6927 | 4.7382 | 1.57098 / 71.3 | element 11 |
| 22 | -38.8085 | 0.1 | air |  |
| 23 | 18.8198 | 1.85 | 1.63004 / 35.7 | element 12 |
| 24 | 11.5212 | 12.05213 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -3.1464E-05 | -6.7673E-08 | -3.4952E-11 |
| 17 | 0 | -4.6831E-05 | -5.7996E-08 | -1.0817E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 11, 16 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
