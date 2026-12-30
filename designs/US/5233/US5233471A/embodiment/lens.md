# Zoom lens, 10 elements, 10 to 60 mm, f/2 to 2.8

- lens: US5233471A/embodiment
- source: US5233471A
- example: Table of the embodiment in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 60
- f_number: 2 to 2.8
- half_field_deg: 23.2 to 4.09
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 10 elements and 4 aspheric
surfaces. The focal length is 10 to 60 mm at f/2 to 2.8, with a half field of 23.2 to 4.09 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 2 | 23.2 | 2.16 | 23.03 | 10.39 | 8.99 | -0.04740874 |
| 2 | 30.3 | not given | not given | 17.69 | 7.5 | 7.22 | 12.16 | -0.1582018 |
| 3 | 60 | 2.8 | 4.09 | 24.76 | 0.43 | 10.55 | 8.83 | -0.2293074 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.99 | 1.71 | 1.805 / 25.5 | element 1 |
| 2 | 19.62 | 6.86 | 1.589 / 61.3 | element 2 |
| 3 | -173.25 | d3 | air | asphere |
| 4 | 32.12 | 1.14 | 1.834 / 37.2 | element 3 |
| 5 | 10.67 | 3.92 | air |  |
| 6 | -13.3 | 1.14 | 1.697 / 48.5 | element 4 |
| 7 | 14.34 | 3.29 | 1.847 / 23.8 | element 5 |
| 8 | -112.88 | d8 | air |  |
| 9 | infinity | 0.57 | air | stop |
| 10 | 16.53 | 4.29 | 1.589 / 61.3 | element 6, asphere |
| 11 | -26.78 | 4.75 | air | asphere |
| 12 | -28.28 | 1.14 | 1.847 / 23.8 | element 7 |
| 13 | 100 | d13 | air |  |
| 14 | 18.66 | 1.14 | 1.785 / 25.7 | element 8 |
| 15 | 11.76 | 5.71 | 1.694 / 53.3 | element 9 |
| 16 | -30.87 | d16 | air | asphere |
| 17 | infinity | 8.29 | 1.517 / 64.2 | element 10 |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.76E-06 | -1.02E-09 | -1.07E-12 | 2.26E-14 |
| 10 | 0 | -2.29E-06 | -2.59E-07 | 8.29E-10 | 1.12E-10 |
| 11 | 0 | 5.44E-05 | -1.97E-07 | -2.15E-09 | 1.64E-10 |
| 16 | 0 | 6.99E-05 | -4.19E-08 | -1.16E-09 | 1.33E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | Table of the embodiment in text.md |
| f_2 | focal length | position 2 | 30.3 | mm | 0.121 | printed | Table of the embodiment in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | Table of the embodiment in text.md |
| total | total length | surface 1 to the image | 88.5 | mm | 0.3 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives focal lengths of 10.08, 30.37 and 59.93; the printed 10.0, 30.3 and 60.0 are
  rounded.
- The image lies at the rear face of the last plate, as printed (total length 88.5).
- The table was read by an AI from the text of the patent and traced before it was taken.
