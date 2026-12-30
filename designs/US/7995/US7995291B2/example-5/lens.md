# Document scanner lens, 6 elements, 27.2 mm, f/4.5, 0.111 times

- lens: US7995291B2/example-5
- source: US7995291B2
- example: Example 5, table 13, in text.md
- type: copier or scanner lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 27.2
- f_number: 4.5
- half_field_deg: 29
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

- Object at a distance of 266.79 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.96 | 1.19 | 1.51742 / 52.4 | element 1 |
| 2 | 6.93 | 1.17 | air |  |
| 3 | 9.41 | 4.27 | 1.83481 / 42.7 | element 2 |
| 4 | -223.15 | 0.81 | 1.74077 / 27.8 | element 3 |
| 5 | 9.38 | 1.97 | air |  |
| 6 | infinity | 0.17 | air | stop |
| 7 | 23.53 | 2.42 | 1.53112 / 55.4 | element 4, asphere |
| 8 | 292.93 | 0.5 | air | asphere |
| 9 | -48.48 | 5.6 | 1.75500 / 52.3 | element 5 |
| 10 | -11.76 | 7.39 | air |  |
| 11 | -10.13 | 1.17 | 1.58364 / 30.2 | element 6, asphere |
| 12 | -19.29 | 15.90023 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 7 | -1.9931 | 1.078E-05 | -7.802E-05 | -7.721E-06 | -9.163E-06 | 4.415E-06 | 1.358E-06 | -1.602E-07 | -1.072E-07 |
| 8 | -0.0001 | -1.78E-04 | 6.476E-05 | -6.989E-05 | 1.777E-06 | 2.469E-06 | 7.882E-08 | -8.793E-08 | 1.215E-09 |
| 11 | -0.4144 | -3.342E-04 | -5.789E-05 | 2.968E-05 | -6.139E-07 | -1.517E-07 | -4.322E-09 | -7.68E-10 | 8.917E-11 |
| 12 | -2 | -4.122E-04 | 4.02E-05 | 7.337E-06 | 5.592E-07 | -5.062E-08 | -1.02E-08 | -4.548E-10 | 1.085E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.2 | mm | 0.109 | printed | lens table of Example 5, table 13 in text.md |
| m | magnification |  | -0.111 |  | 0.003 | printed | table 13 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It is calculated so that the printed magnification follows,
  without the platen glass and the 1.1 mm cover glass in front of the sensor.
- KA in the patent is 1 + K.
- The table was read by an AI from the text of the patent and traced before it was taken.
