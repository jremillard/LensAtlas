# Zoom lens, 7 elements, 5.8 to 14.5 mm, f/3.15 to 4.9

- lens: US6829102B2/embodiment-2
- source: US6829102B2
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 14.5
- f_number: 3.15 to 4.9
- half_field_deg: 40.11 to 18.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, and camera and portable information
terminal for utilizing zoom lens". It has 7 elements and 4 aspheric surfaces. The focal length is
5.8 to 14.5 mm at f/3.15 to 4.9, with a half field of 40.11 to 18.05 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 3.15 | 40.11 | 15.164 | 2.79 | 4.905 | 1.932546 |
| 2 | 9.16 | not given | not given | 6.403 | 7.837 | 4.859 | 1.932435 |
| 3 | 14.5 | 4.9 | 18.05 | 1.5 | 17.561 | 3.062 | 1.932867 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.073 | 1.2 | 1.773 / 49.6 | element 1 |
| 2 | 6.51 | 3.26 | air |  |
| 3 | 85.776 | 1.2 | 1.76215 / 50.11 | element 2 |
| 4 | 7.759 | 1.19 | air | asphere |
| 5 | 10.15 | 3.61 | 1.71468 / 28.53 | element 3, asphere |
| 6 | -775.059 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 9.8 | 4 | 1.83364 / 38.33 | element 4, asphere |
| 9 | -15.342 | 4 | 1.847 / 23.8 | element 5 |
| 10 | 8.775 | 0.55 | air |  |
| 11 | 29.125 | 1.61 | 1.75217 / 50.61 | element 6 |
| 12 | -14.404 | d12 | air |  |
| 13 | 19.576 | 1.77 | 1.487 / 70.4 | element 7, asphere |
| 14 | -139.674 | d14 | air |  |
| 15 | infinity | 3.25 | 1.5168 / 64.2 | filter or cover plate |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.34743 | -2.4795E-04 | -1.39275E-06 | -1.5318E-07 | 2.75855E-09 |
| 5 | -0.61459 | -1.46495E-04 | 1.18096E-06 | -1.63712E-07 | 3.75701E-09 |
| 8 | -0.31246 | -6.6353E-05 | -2.44299E-06 | 2.63958E-07 | -1.0419E-08 |
| 13 | 0.41267 | -3.69517E-05 | 4.47121E-06 | -2.1608E-07 | 3.96634E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.0232 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 9.16 | mm | 0.0366 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 14.5 | mm | 0.058 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the table prints the index 1.88364 for surface 8. With 1.83364 the three focal lengths
  come out as printed and the image stays in one place.
- The table was read by an AI from the text of the patent and traced before it was taken.
