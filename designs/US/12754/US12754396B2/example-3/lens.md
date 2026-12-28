# Wide-angle lens, 16 elements, 24.257 mm, f/2.55

- lens: US12754396B2/example-3
- source: US12754396B2
- example: Example 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.257
- f_number: 2.55
- half_field_deg: 49.45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 16 elements and 8 aspheric
surfaces. The focal length is 24.257 mm at f/2.55, with a half field of 49.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.451 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.3629 | 1.5 | 1.8042 / 46.5 | element 1 |
| 2 | 17.7043 | 2.8813 | air |  |
| 3 | 24.381 | 1.5 | 1.55332 / 71.7 | element 2, asphere |
| 4 | 16.934 | 12.3584 | air | asphere |
| 5 | -65.6294 | 3 | 1.437 / 95.1 | element 3 |
| 6 | 30.836 | 0.01 | 1.56732 / 42.8 | element 4 |
| 7 | 30.836 | 10 | 1.85883 / 30 | element 5 |
| 8 | -406.3603 | 1.9303 | air |  |
| 9 | -32.6178 | 3 | 1.92119 / 24 | element 6 |
| 10 | 305.9965 | 0.3113 | air |  |
| 11 | 37.3649 | 6.4307 | 1.80998 / 40.9 | element 7, asphere |
| 12 | -57.5749 | 2.7501 | air | asphere |
| 13 | 50.3717 | 1.2 | 1.73037 / 32.2 | element 8 |
| 14 | 19.9152 | 0.01 | 1.56732 / 42.8 | element 9 |
| 15 | 19.9152 | 7.2716 | 1.55032 / 75.5 | element 10 |
| 16 | -24.8424 | 0.3 | air |  |
| 17 | infinity | 2.3987 | air | stop |
| 18 | 98.7783 | 2.9356 | 1.98612 / 16.5 | element 11 |
| 19 | -98.5867 | 0.5591 | air |  |
| 20 | -60.9844 | 1.1 | 1.68948 / 31 | element 12, asphere |
| 21 | 28.7132 | 9.8659 | air | asphere |
| 22 | 162.5585 | 10 | 1.76801 / 49.2 | element 13, asphere |
| 23 | -29.9345 | 0.4791 | air | asphere |
| 24 | -100.8859 | 3 | 1.85451 / 25.2 | element 14 |
| 25 | 37.2026 | 0.01 | 1.56732 / 42.8 | element 15 |
| 26 | 37.2026 | 10 | 1.4586 / 90.2 | element 16 |
| 27 | 1214.7819 | 15.8 | air |  |
| 28 | infinity | 1.8 | 1.5168 / 64.2 |  |
| 29 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 5.59949E-05 | -2.59502E-07 | 9.67356E-10 | -1.73257E-12 | 0 |
| 4 | 0 | 5.14597E-05 | -2.98651E-07 | 5.89498E-10 | 8.4857E-13 | -1.2811E-14 |
| 11 | 0 | 2.03064E-05 | 7.18983E-08 | 9.13336E-10 | -5.15473E-12 | 1.8916E-14 |
| 12 | 0 | 4.20573E-05 | 6.17012E-08 | 1.98129E-09 | -1.27618E-11 | 5.9842E-14 |
| 20 | 0 | 8.73798E-06 | -1.03852E-07 | 6.78746E-10 | -1.71434E-12 | 0 |
| 21 | 0 | 1.00306E-05 | -8.76378E-08 | 5.24669E-10 | -1.49547E-12 | 0 |
| 22 | 0 | 2.2435E-06 | 5.34595E-08 | 5.13254E-11 | -5.65956E-14 | -3.26968E-17 |
| 23 | 0 | 1.4783E-05 | 2.42231E-08 | 1.10549E-10 | -7.71866E-14 | 8.45625E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.2569 | mm | 0.097 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 19.1 | mm | 0.0764 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.451 deg | 27.5 | mm | 0.55 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
