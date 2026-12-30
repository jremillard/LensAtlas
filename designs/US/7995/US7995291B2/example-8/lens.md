# Document scanner lens, 6 elements, 27 mm, f/4.5, 0.111 times

- lens: US7995291B2/example-8
- source: US7995291B2
- example: Example 8, table 22, in text.md
- type: copier or scanner lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 27
- f_number: 4.5
- half_field_deg: 28.8
- wavelength_um: 0.5876
- reading: AI

## Description

A lens that images a page of paper on a line sensor, by Fujinon from the patent "Image reading lens
system and image reading apparatus". It has 6 elements, two of them with aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 267.92 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.68 | 1.97 | 1.58364 / 30.2 | element 1, asphere |
| 2 | 10.15 | 1.6 | air | asphere |
| 3 | 12.62 | 4.02 | 1.83481 / 42.7 | element 2 |
| 4 | -91.82 | 0.86 | 1.69895 / 30.1 | element 3 |
| 5 | 10.24 | 2.85 | air |  |
| 6 | infinity | 0 | air | stop |
| 7 | 14.02 | 2.26 | 1.53112 / 55.4 | element 4, asphere |
| 8 | 23.67 | 1.18 | air | asphere |
| 9 | 48.77 | 7.56 | 1.83481 / 42.7 | element 5 |
| 10 | -12.47 | 2.63 | air |  |
| 11 | -8.45 | 1.07 | 1.68893 / 31.1 | element 6 |
| 12 | -42.83 | 15.92261 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0487 | -1.779E-04 | 6.039E-05 | 7.14E-06 | -5.379E-07 | -1.18E-07 | -1.993E-09 | 1.224E-09 | -4.427E-11 |
| 2 | -0.0001 | -3.137E-04 | 1.885E-04 | 2.556E-06 | -1.013E-08 | 4.292E-08 | -2.05E-08 | -5.041E-09 | 1.053E-09 |
| 7 | -2 | 3.122E-04 | -3.263E-04 | 1.117E-04 | 1.984E-05 | -1.256E-06 | -2.637E-06 | -8.595E-07 | 3.413E-07 |
| 8 | -2 | 2.075E-04 | -2.596E-04 | 5.192E-05 | 1.587E-06 | -1.203E-06 | -3.39E-07 | -3.308E-08 | 2.713E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27 | mm | 0.108 | printed | lens table of Example 8, table 22 in text.md |
| m | magnification |  | -0.111 |  | 0.003 | printed | table 22 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It is calculated so that the printed magnification follows,
  without the platen glass and the 1.1 mm cover glass in front of the sensor.
- KA in the patent is 1 + K.
- In table 22 the glass 1.69895 / 30.1 stands in the row of surface 5. That makes the lens 6.7 mm
  long in focus and leaves the cemented lens without a second glass. In the row of surface 4 the
  printed 27.0 mm follows and the lens is sharp, so it stands there.
- The table was read by an AI from the text of the patent and traced before it was taken.
