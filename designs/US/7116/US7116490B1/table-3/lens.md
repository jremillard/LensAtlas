# Zoom lens, 7 elements, 7.57 to 21.72 mm, f/3.65 to 6.81

- lens: US7116490B1/table-3
- source: US7116490B1
- example: Table 3 and the two tables behind it in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.57 to 21.72
- f_number: 3.65 to 6.81
- half_field_deg: 29.5 to 11.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Aiptek International Inc. from the patent "Zoom lens". It has 7 elements and 4
aspheric surfaces. The focal length is 7.57 to 21.72 mm at f/3.65 to 6.81, with a half field of 29.5
to 11.1 degrees. The table gives 3 positions.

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
| 1 | 7.57 | 3.65 | 29.5 | 12.72 | 0.75 | 0.4362255 |
| 2 | 13.02 | 4.86 | 18.2 | 5.41 | 4.39 | 0.3212131 |
| 3 | 21.72 | 6.81 | 11.1 | 1.34 | 10.22 | 0.1242252 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.5 | 1 | 1.72824 / 28.44 | element 1 |
| 2 | 5.495 | 2.28 | air |  |
| 3 | -23.059 | 1 | 1.6204 / 60.29 | element 2 |
| 4 | 13.988 | 0.1 | air |  |
| 5 | 9.757 | 2.16 | 1.80517 / 25.4 | element 3 |
| 6 | 206.708 | d6 | air |  |
| 7 | infinity | 0.3 | air | stop |
| 8 | 5.976097 | 1.94 | 1.49175 / 57.45 | element 4, asphere |
| 9 | -21.033038 | 0.1 | air | asphere |
| 10 | 17.214 | 1.96 | 1.51426 / 53.97 | element 5 |
| 11 | -7.582 | 3.21 | 1.80517 / 25.4 | element 6 |
| 12 | 148.375 | 7.28 | air |  |
| 13 | -19.53397 | 1.17 | 1.52539 / 56.24 | element 7, asphere |
| 14 | 36.672257 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.51679 / 64.14 | plate |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.6 | 1.51632 / 64.11 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | 3.87023E-04 | 1.5349E-04 | -2.72088E-05 | 7.7098E-06 | -1.31711E-06 | 1.56713E-07 | -7.72594E-09 |
| 9 | 0 | 9.46907E-04 | 2.99409E-04 | -9.07047E-05 | 2.76154E-05 | -4.80181E-06 | 5.00281E-07 | -2.15897E-08 |
| 13 | 0 | -7.80694E-03 | 1.17607E-04 | -2.22742E-05 | 5.58135E-07 | 0 | 0 | 0 |
| 14 | 0 | -6.59119E-03 | 3.73275E-04 | -6.81632E-05 | 1.20272E-05 | -1.37049E-06 | 8.29029E-08 | -1.99862E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.57 | mm | 0.0303 | printed | Table 3 and the two tables behind it in text.md |
| f_2 | focal length | position 2 | 13.02 | mm | 0.0521 | printed | Table 3 and the two tables behind it in text.md |
| f_3 | focal length | position 3 | 21.72 | mm | 0.0869 | printed | Table 3 and the two tables behind it in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the curvature of the aspheric surfaces; the radius here is one over it.
- The table was read by an AI from the text of the patent and traced before it was taken.
