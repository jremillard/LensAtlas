# Zoom lens, 7 elements, 7.3 to 20.94 mm, f/3.65 to 6.81

- lens: US7116490B1/table-2
- source: US7116490B1
- example: Table 2 and the two tables behind it in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.3 to 20.94
- f_number: 3.65 to 6.81
- half_field_deg: 30.5 to 11.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Aiptek International Inc. from the patent "Zoom lens". It has 7 elements and 4
aspheric surfaces. The focal length is 7.3 to 20.94 mm at f/3.65 to 6.81, with a half field of 30.5
to 11.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 7.3 | 3.65 | 30.5 | 13.4 | 0.5 | 0.4426128 |
| 2 | 12.55 | 4.86 | 18.8 | 5.66 | 3.96 | 0.3455688 |
| 3 | 20.94 | 6.81 | 11.5 | 1.35 | 9.49 | 0.2013593 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.491 | 1 | 1.72824 / 28.4 | element 1 |
| 2 | 5.548 | 2.33 | air |  |
| 3 | -24.226 | 1 | 1.63095 / 58.3 | element 2 |
| 4 | 14.706 | 0.1 | air |  |
| 5 | 9.95 | 2.14 | 1.80517 / 25.4 | element 3 |
| 6 | 178.49 | d6 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 8.444481 | 1.87 | 1.52539 / 56.2 | element 4, asphere |
| 9 | -10.652914 | 0.1 | air | asphere |
| 10 | 16.876 | 1.75 | 1.50784 / 59.5 | element 5 |
| 11 | -9.869 | 1.89 | 1.79801 / 25.6 | element 6 |
| 12 | 34.275 | 8.52 | air |  |
| 13 | -37.369347 | 1.05 | 1.52539 / 56.2 | element 7, asphere |
| 14 | 20.919732 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.51679 / 64.1 | plate |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.6 | 1.51632 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | -8.64755E-04 | 5.61637E-05 | -3.89544E-05 | 8.64668E-06 | -1.51626E-06 | 1.59138E-07 | -7.72594E-09 |
| 9 | 0 | -6.2469E-04 | 1.66107E-04 | -9.55553E-05 | 2.66903E-05 | -4.90176E-06 | 5.00319E-07 | -2.15849E-08 |
| 13 | 0 | -9.91816E-03 | 4.20993E-04 | -6.02031E-05 | 1.9537E-06 | 0 | 0 | 0 |
| 14 | 0 | -9.004E-03 | 7.00474E-04 | -9.90318E-05 | 1.10701E-05 | -9.07186E-07 | 4.50373E-08 | -9.47655E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.3 | mm | 0.0292 | printed | Table 2 and the two tables behind it in text.md |
| f_2 | focal length | position 2 | 12.55 | mm | 0.0502 | printed | Table 2 and the two tables behind it in text.md |
| f_3 | focal length | position 3 | 20.94 | mm | 0.0838 | printed | Table 2 and the two tables behind it in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the curvature of the aspheric surfaces; the radius here is one over it.
- The table was read by an AI from the text of the patent and traced before it was taken.
