# Document scanner lens, 6 elements, 31.9 mm, f/4.5, 0.22 times

- lens: US7995291B2/example-3
- source: US7995291B2
- example: Example 3, table 7, in text.md
- type: copier or scanner lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.9
- f_number: 4.5
- half_field_deg: 39.8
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

- Object at a distance of 169.82 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.74 | 2.07 | 1.58364 / 30.2 | element 1, asphere |
| 2 | 8.59 | 8.23 | air | asphere |
| 3 | 19.62 | 4.55 | 1.75500 / 52.3 | element 2 |
| 4 | -29.11 | 0.96 | 1.66680 / 33.1 | element 3 |
| 5 | 24.91 | 2.17 | air |  |
| 6 | infinity | 0.82 | air | stop |
| 7 | 51.37 | 2.65 | 1.83400 / 37.2 | element 4 |
| 8 | -64.73 | 1.78 | air |  |
| 9 | -22.02 | 3.42 | 1.53112 / 55.4 | element 5, asphere |
| 10 | -12.82 | 12.32 | air | asphere |
| 11 | -13.36 | 3 | 1.80518 / 25.4 | element 6 |
| 12 | -29.59 | 17.71789 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.4742 | 3.724E-05 | -2.226E-05 | -3.336E-06 | 1.408E-07 | 1.505E-08 | -5.872E-10 | -1.265E-10 | 5.953E-12 |
| 2 | -0.8448 | 8.508E-05 | -1.993E-05 | -2.973E-07 | 2.721E-07 | -6.425E-09 | 2.184E-09 | 4.589E-10 | -3.891E-11 |
| 9 | -0.2507 | 6.499E-05 | -8.047E-05 | 4.324E-06 | -7.424E-07 | -9.456E-10 | 2.83E-08 | 1.162E-09 | -6.86E-10 |
| 10 | -0.0086 | 4.906E-05 | -2.943E-05 | 1.32E-05 | -1.455E-06 | -1.642E-07 | 2.18E-08 | 5.445E-09 | -6.412E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.9 | mm | 0.128 | printed | lens table of Example 3, table 7 in text.md |
| m | magnification |  | -0.22 |  | 0.003 | printed | table 7 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It is calculated so that the printed magnification follows,
  without the platen glass and the 1.1 mm cover glass in front of the sensor.
- KA in the patent is 1 + K.
- The table was read by an AI from the text of the patent and traced before it was taken.
