# Document scanner lens, 6 elements, 31.7 mm, f/4.5, 0.22 times

- lens: US7995291B2/example-4
- source: US7995291B2
- example: Example 4, table 10, in text.md
- type: copier or scanner lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.7
- f_number: 4.5
- half_field_deg: 40.1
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

- Object at a distance of 168.67 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.78 | 1.61 | 1.58364 / 30.2 | element 1, asphere |
| 2 | 21.52 | 8.78 | air | asphere |
| 3 | 19.14 | 5.26 | 1.83481 / 42.7 | element 2 |
| 4 | -29.49 | 1.03 | 1.66680 / 33.1 | element 3 |
| 5 | 21.08 | 2.9 | air |  |
| 6 | infinity | 0 | air | stop |
| 7 | 18.97 | 4.13 | 1.53112 / 55.4 | element 4, asphere |
| 8 | 41.99 | 1.79 | air | asphere |
| 9 | -76.71 | 3.39 | 1.71300 / 53.9 | element 5 |
| 10 | -19.23 | 10.73 | air |  |
| 11 | -12.78 | 2.65 | 1.76182 / 26.5 | element 6 |
| 12 | -28.44 | 18.65444 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.012E-04 | 5.423E-05 | -1.456E-06 | -2.218E-07 | -5.272E-09 | 6.993E-10 | 7.045E-11 | -4.134E-12 |
| 2 | -0.0168 | 3.112E-04 | 1.064E-04 | -3.114E-06 | 8.315E-08 | 1.358E-08 | -6.669E-10 | -1.687E-10 | 2.346E-11 |
| 7 | -1.8864 | 7.287E-05 | -4.863E-05 | 5.291E-05 | -1.622E-05 | 2.282E-06 | 2.368E-07 | -1.329E-07 | 1.316E-08 |
| 8 | -0.0002 | -5.071E-05 | 1.267E-04 | -2.03E-05 | 2.21E-06 | 3.387E-07 | -6.166E-08 | -7.181E-09 | 1.262E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.7 | mm | 0.127 | printed | lens table of Example 4, table 10 in text.md |
| m | magnification |  | -0.22 |  | 0.003 | printed | table 10 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It is calculated so that the printed magnification follows,
  without the platen glass and the 1.1 mm cover glass in front of the sensor.
- KA in the patent is 1 + K.
- The table was read by an AI from the text of the patent and traced before it was taken.
