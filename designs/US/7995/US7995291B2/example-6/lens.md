# Document scanner lens, 6 elements, 27 mm, f/4.5, 0.111 times

- lens: US7995291B2/example-6
- source: US7995291B2
- example: Example 6, table 16, in text.md
- type: copier or scanner lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 27
- f_number: 4.5
- half_field_deg: 29.1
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

- Object at a distance of 266.66 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.62 | 1 | 1.58144 / 40.7 | element 1 |
| 2 | 7.74 | 0.87 | air |  |
| 3 | 9.69 | 4.45 | 1.83481 / 42.7 | element 2 |
| 4 | -86.44 | 0.82 | 1.74077 / 27.8 | element 3 |
| 5 | 12.99 | 1.91 | air |  |
| 6 | infinity | 4.24 | air | stop |
| 7 | -480.05 | 3.22 | 1.83400 / 37.2 | element 4 |
| 8 | -21.41 | 0.34 | air |  |
| 9 | -344.63 | 4.77 | 1.53112 / 55.4 | element 5, asphere |
| 10 | -10.39 | 2.28 | air | asphere |
| 11 | -11 | 2.1 | 1.58364 / 30.2 | element 6, asphere |
| 12 | 61.39 | 15.88816 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 9 | 0 | 2.329E-05 | 1.29E-05 | -3.263E-06 | 1.538E-07 | -5.566E-08 | -1.877E-08 | -1.22E-09 | 7.879E-11 |
| 10 | -0.95481 | 4.55E-04 | 6.982E-05 | -1.775E-06 | 9.245E-08 | -8.982E-08 | -1.717E-08 | -1.32E-09 | 1.627E-10 |
| 11 | -0.97521 | 8.766E-04 | 6.974E-06 | 1.096E-05 | -1.635E-06 | -1.126E-07 | 8.231E-09 | 1.662E-09 | -4.373E-11 |
| 12 | -2 | 3.05E-04 | -5.642E-06 | -4.8E-06 | 3.268E-07 | 1.813E-08 | 6.886E-10 | 1.157E-10 | -2.39E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27 | mm | 0.108 | printed | lens table of Example 6, table 16 in text.md |
| m | magnification |  | -0.111 |  | 0.003 | printed | table 16 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It is calculated so that the printed magnification follows,
  without the platen glass and the 1.1 mm cover glass in front of the sensor.
- KA in the patent is 1 + K.
- The table was read by an AI from the text of the patent and traced before it was taken.
