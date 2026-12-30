# Document scanner lens, 6 elements, 31 mm, f/4.5, 0.22 times

- lens: US7995291B2/example-2
- source: US7995291B2
- example: Example 2, table 4, in text.md
- type: copier or scanner lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31
- f_number: 4.5
- half_field_deg: 39.9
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

- Object at a distance of 171.24 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.48 | 1.46 | 1.75520 / 27.5 | element 1 |
| 2 | 11.61 | 2.08 | air |  |
| 3 | 17.34 | 6.27 | 1.83481 / 42.7 | element 2 |
| 4 | -121.71 | 1.09 | 1.66680 / 33.1 | element 3 |
| 5 | 31.3 | 3.44 | air |  |
| 6 | infinity | 2.85 | air | stop |
| 7 | 50.69 | 7.49 | 1.61800 / 63.3 | element 4 |
| 8 | -26.64 | 1.6 | air |  |
| 9 | -27.78 | 4.58 | 1.53112 / 55.4 | element 5, asphere |
| 10 | -13.76 | 7.89 | air | asphere |
| 11 | -20 | 3.55 | 1.58364 / 30.2 | element 6, asphere |
| 12 | 38.89 | 15.8507 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 9 | -2 | -1.153E-04 | 1.933E-05 | -7.928E-06 | 4.234E-07 | 6.59E-08 | 4.748E-09 | -5.739E-10 | -1.235E-11 |
| 10 | -2 | -2.636E-04 | 2.886E-06 | -2.47E-06 | -6.847E-07 | 3.602E-09 | 8.835E-09 | 1.134E-09 | -1.151E-10 |
| 11 | -0.0022 | -1.365E-03 | -1.08E-04 | 1.966E-05 | -2.589E-06 | 1.949E-09 | 1.202E-08 | 6.484E-10 | -7.41E-11 |
| 12 | -2 | -1.298E-03 | -5.434E-05 | 3.257E-06 | 1.566E-07 | -1.558E-09 | -3.149E-10 | -9.408E-12 | 6.107E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31 | mm | 0.124 | printed | lens table of Example 2, table 4 in text.md |
| m | magnification |  | -0.22 |  | 0.003 | printed | table 4 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It is calculated so that the printed magnification follows,
  without the platen glass and the 1.1 mm cover glass in front of the sensor.
- KA in the patent is 1 + K.
- The table was read by an AI from the text of the patent and traced before it was taken.
