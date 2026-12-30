# Zoom lens, 10 elements, 2.255 to 21.3154 mm, f/1.7 to 2.3

- lens: US6342973B1/example-9
- source: US6342973B1
- example: Numerical example 9, tables 27 to 29, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.255 to 21.3154
- f_number: 1.7 to 2.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 2.255 to 21.3154 mm at f/1.7 to 2.3. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 2.255 | 1.7 | 0.77 | 8.8922 | 3.9433 | 4.2589 | 1.190137 |
| 2 | 14.6362 | 2.28 | 7.7987 | 1.8636 | 1.3145 | 6.8877 | 1.190034 |
| 3 | 21.3154 | 2.3 | 8.7622 | 0.9 | 1.8267 | 6.3755 | 1.17959 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.7268 | 0.85 | 1.84666 / 23.8 | element 1 |
| 2 | 15.6957 | 2.7439 | 1.58913 / 61.3 | element 2 |
| 3 | -36.3411 | 0.2 | air |  |
| 4 | 10.0642 | 1.9019 | 1.6935 / 53.3 | element 3, asphere |
| 5 | 31.4532 | d5 | air |  |
| 6 | 46.3108 | 0.6 | 1.835 / 43 | element 4 |
| 7 | 3.499 | 1.3895 | air |  |
| 8 | -4.5693 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 4.1432 | 1.222 | 1.84666 / 23.8 | element 6 |
| 10 | -63.731 | d10 | air |  |
| 11 | 8.1389 | 1.0752 | 1.58313 / 59.5 | element 7, asphere |
| 12 | -71.35 | 2 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 7.6725 | 0.9818 | 1.58313 / 59.5 | element 8, asphere |
| 15 | infinity | 0.6 | 1.84666 / 23.8 | element 9 |
| 16 | 6.574 | 1.7577 | 1.6968 / 55.5 | element 10 |
| 17 | -8.1483 | d17 | air |  |
| 18 | infinity | 1.2 | 1.5168 / 64.2 | filter and cover as one block |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -6.58E-06 | -2.063E-07 | 0 | 0 |
| 11 | 0 | -4.352E-04 | 1.329E-05 | -9.963E-06 | 8.832E-07 |
| 14 | 0 | -1.439E-03 | -5.343E-06 | 6.045E-06 | -7.214E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.255 | mm | 0.00902 | printed | Numerical example 9, tables 27 to 29, in text.md |
| f_2 | focal length | position 2 | 14.6362 | mm | 0.0585 | printed | Numerical example 9, tables 27 to 29, in text.md |
| f_3 | focal length | position 3 | 21.3154 | mm | 0.0853 | printed | Numerical example 9, tables 27 to 29, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** the term A4 of surface 14 is printed as -4.439E-03. With -1.439E-03 the
  axis rays meet within 0.02 mm at all three positions, as printed they miss each other by up to 4.6
  mm. Example 8 has the same fault.
- The table was read by an AI from the text of the patent and traced before it was taken.
