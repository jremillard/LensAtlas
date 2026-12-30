# Document scanner lens, 6 elements, 31.4 mm, f/4.5, 0.22 times

- lens: US7995291B2/example-1
- source: US7995291B2
- example: Example 1, table 1, in text.md
- type: copier or scanner lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.4
- f_number: 4.5
- half_field_deg: 39.7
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

- Object at a distance of 173.76 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.98 | 1.34 | 1.59551 / 39.2 | element 1 |
| 2 | 10.16 | 1.73 | air |  |
| 3 | 14.17 | 4.9 | 1.83481 / 42.7 | element 2 |
| 4 | 369.49 | 0.99 | 1.84666 / 23.8 | element 3 |
| 5 | 22.54 | 3.09 | air |  |
| 6 | infinity | 0.01 | air | stop |
| 7 | 22.47 | 2.27 | 1.53112 / 55.4 | element 4, asphere |
| 8 | 48.26 | 0.64 | air | asphere |
| 9 | -91.65 | 10.9 | 1.75500 / 52.3 | element 5 |
| 10 | -16.3 | 11.58 | air |  |
| 11 | -14.05 | 2.46 | 1.58364 / 30.2 | element 6, asphere |
| 12 | -85.64 | 15.88177 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 7 | -0.0031 | 8.346E-06 | 9.859E-06 | 2.831E-05 | -8.065E-06 | -6.517E-07 | 4.165E-07 | 1.014E-07 | -2.96E-08 |
| 8 | 0 | -9.93E-05 | 1.711E-04 | -2.352E-05 | 6.034E-07 | 4.713E-07 | 2.772E-08 | -9.005E-09 | -3.832E-10 |
| 11 | 0 | -9.658E-04 | -2.778E-05 | 3.558E-06 | -3.003E-07 | 1.003E-09 | 1.526E-09 | 1.509E-10 | -1.137E-11 |
| 12 | 0 | -9.484E-04 | 1.027E-06 | 9.595E-07 | 9.006E-08 | 4.936E-10 | -1.723E-10 | -9.511E-12 | 4.33E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.4 | mm | 0.126 | printed | lens table of Example 1, table 1 in text.md |
| m | magnification |  | -0.22 |  | 0.003 | printed | table 1 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It is calculated so that the printed magnification follows,
  without the platen glass and the 1.1 mm cover glass in front of the sensor.
- KA in the patent is 1 + K.
- The table was read by an AI from the text of the patent and traced before it was taken.
