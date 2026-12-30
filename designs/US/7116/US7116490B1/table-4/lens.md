# Zoom lens, 7 elements, 7.45 to 21.39 mm, f/3.65 to 6.81

- lens: US7116490B1/table-4
- source: US7116490B1
- example: Table 4 and the two tables behind it in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.45 to 21.39
- f_number: 3.65 to 6.81
- half_field_deg: 29.9 to 11.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Aiptek International Inc. from the patent "Zoom lens". It has 7 elements and 4
aspheric surfaces. The focal length is 7.45 to 21.39 mm at f/3.65 to 6.81, with a half field of 29.9
to 11.2 degrees. The table gives 3 positions.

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
| 1 | 7.45 | 3.65 | 29.9 | 12.59 | 0.5 | 0.4248908 |
| 2 | 12.82 | 4.86 | 18.4 | 5.36 | 4.09 | 0.3145256 |
| 3 | 21.39 | 6.81 | 11.2 | 1.33 | 9.85 | 0.119816 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.773 | 1 | 1.72824 / 28.44 | element 1 |
| 2 | 5.46 | 2.27 | air |  |
| 3 | -23.041 | 1 | 1.6204 / 60.29 | element 2 |
| 4 | 13.489 | 0.1 | air |  |
| 5 | 9.624 | 2.17 | 1.80517 / 25.4 | element 3 |
| 6 | 268.499 | d6 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 6.056324 | 1.9 | 1.49175 / 57.45 | element 4, asphere |
| 9 | -24.940355 | 0.1 | air | asphere |
| 10 | 26.419 | 1.94 | 1.50324 / 59.96 | element 5 |
| 11 | -6.716 | 2.12 | 1.80517 / 25.4 | element 6 |
| 12 | -36.304 | 8.98 | air |  |
| 13 | -58.841805 | 1 | 1.52539 / 56.24 | element 7, asphere |
| 14 | 14.724667 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.51679 / 64.14 | plate |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.6 | 1.51632 / 64.11 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | 5.5712E-04 | 1.57559E-04 | -2.57494E-05 | 7.9133E-06 | -1.3626E-06 | 1.59556E-07 | -7.72594E-09 |
| 9 | 0 | 1.10145E-03 | 2.8665E-04 | -8.14801E-05 | 2.64364E-05 | -4.71727E-06 | 5.00281E-07 | -2.15897E-08 |
| 13 | 0 | -1.02054E-02 | 6.60497E-04 | -8.11175E-05 | 3.3694E-06 | 0 | 0 | 0 |
| 14 | 0 | -9.65548E-03 | 9.51602E-04 | -1.29765E-04 | 1.28659E-05 | -8.70274E-07 | 3.57138E-08 | -6.26776E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.45 | mm | 0.0298 | printed | Table 4 and the two tables behind it in text.md |
| f_2 | focal length | position 2 | 12.82 | mm | 0.0513 | printed | Table 4 and the two tables behind it in text.md |
| f_3 | focal length | position 3 | 21.39 | mm | 0.0856 | printed | Table 4 and the two tables behind it in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the curvature of the aspheric surfaces; the radius here is one over it.
- The table was read by an AI from the text of the patent and traced before it was taken.
