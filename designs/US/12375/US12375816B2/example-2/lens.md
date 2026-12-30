# Fisheye lens, 7 elements, 1.3 mm, f/2.8

- lens: US12375816B2/example-2
- source: US12375816B2
- example: Example 2, in text.md
- type: fisheye lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.3
- f_number: 2.8
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens by Canon from a patent on image pickup systems. It has 7 elements and 6 aspheric
surfaces. The focal length is 1.3 mm at f/2.8, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.4 | 1.5 | 1.789 / 47.9 | element 1, asphere |
| 2 | 8.01 | 2.18 | air | asphere |
| 3 | 8.94 | 1.23 | 1.770 / 48.9 | element 2 |
| 4 | 2.38 | 2.14 | air |  |
| 5 | -18.79 | 2.35 | 1.851 / 40.1 | element 3, asphere |
| 6 | -63.71 | 0.38 | air | asphere |
| 7 | 5.12 | 1.96 | 1.611 / 34.6 | element 4 |
| 8 | -10.26 | 1.4 | air |  |
| 9 | -154.62 | 1.78 | 1.666 / 54.0 | element 5 |
| 10 | -2.35 | 0.4 | 1.895 / 21.3 | element 6 |
| 11 | -56.68 | 0.1 | air |  |
| 12 | 5.18 | 4.54 | 1.583 / 59.4 | element 7, asphere |
| 13 | -1.79 | 1 | air | asphere |
| 14 | infinity | 0.65 | 1.516 / 64.1 | filter |
| 15 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.794E-04 | -3.428E-06 | -1.765E-09 | 4.845E-10 | 0 | 0 | 0 |
| 2 | 0 | -9.885E-04 | 1.577E-05 | -1.506E-07 | -1.088E-10 | 0 | 0 | 0 |
| 5 | 0 | 3.653E-03 | -1.06E-04 | -6.7E-05 | 3.041E-06 | 1.388E-06 | 0 | 0 |
| 6 | 0 | 3.105E-05 | -2.642E-04 | -9.134E-05 | 3.857E-05 | -4.037E-06 | 0 | 0 |
| 12 | -0.4884 | -5.567E-03 | 3.275E-04 | -9.07E-06 | 1.374E-07 | -1.218E-09 | 6.168E-12 | -1.415E-14 |
| 13 | -2.445 | -6.647E-03 | 1.385E-03 | -2.008E-04 | 1.624E-05 | -6.596E-07 | 1.281E-08 | -9.506E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3 | mm | 0.0072 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
