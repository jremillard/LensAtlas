# Document scanner lens, 6 elements, 26.9 mm, f/4.5, 0.111 times

- lens: US7995291B2/example-7
- source: US7995291B2
- example: Example 7, table 19, in text.md
- type: copier or scanner lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 26.9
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

- Object at a distance of 269.03 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.78 | 2 | 1.58364 / 30.2 | element 1, asphere |
| 2 | 8.84 | 0.91 | air | asphere |
| 3 | 13.18 | 4.02 | 1.71300 / 53.9 | element 2 |
| 4 | -20.71 | 0.79 | 1.62004 / 36.3 | element 3 |
| 5 | 11.83 | 1.6 | air |  |
| 6 | infinity | 0.46 | air | stop |
| 7 | 65.66 | 5.42 | 1.83481 / 42.7 | element 4 |
| 8 | -16.74 | 0.76 | air |  |
| 9 | -27.78 | 3.18 | 1.53112 / 55.4 | element 5, asphere |
| 10 | -11.71 | 3.79 | air | asphere |
| 11 | -8.89 | 1.06 | 1.62588 / 35.7 | element 6 |
| 12 | -49.87 | 15.83628 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.4426 | -3.826E-05 | -1.315E-06 | -1.034E-06 | 2.96E-07 | -8.591E-08 | -1.481E-08 | -6.827E-09 | 8.089E-10 |
| 2 | -0.2369 | -1.699E-05 | 1.166E-04 | 8.32E-06 | 1.858E-06 | -5.07E-08 | -7.168E-08 | -1.452E-08 | 3.061E-09 |
| 9 | -2 | 1.621E-04 | 6.916E-05 | 4.165E-05 | -3.941E-06 | -4.525E-08 | 7.164E-08 | 2.72E-08 | -3.853E-09 |
| 10 | -0.5068 | 1.636E-04 | -4.546E-05 | 2.681E-05 | -7.745E-07 | -6.014E-07 | 5.121E-08 | 2.321E-08 | -1.877E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.9 | mm | 0.108 | printed | lens table of Example 7, table 19 in text.md |
| m | magnification |  | -0.111 |  | 0.003 | printed | table 19 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It is calculated so that the printed magnification follows,
  without the platen glass and the 1.1 mm cover glass in front of the sensor.
- KA in the patent is 1 + K.
- The table was read by an AI from the text of the patent and traced before it was taken.
