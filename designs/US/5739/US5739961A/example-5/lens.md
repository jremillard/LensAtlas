# Zoom lens, 11 elements, 1 to 12.32 mm, f/1.85 to 2.36

- lens: US5739961A/example-5
- source: US5739961A
- example: Example 5 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.32
- f_number: 1.85 to 2.36
- half_field_deg: 35.95 to 3.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 1 aspheric
surface. The focal length is 1 to 12.32 mm at f/1.85 to 2.36, with a half field of 35.95 to 3.35
degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d17 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 35.95 | 0.18 | 4.79 | 1.86 | 0.9757529 |
| 2 | 5.69 | not given | not given | 3.51 | 0.55 | 0.98 | 2.753455 |
| 3 | 12.32 | 2.36 | 3.35 | 4.94 | 0.32 | 1.46 | 1.082025 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.874 | 0.27 | 1.84666 / 23.8 | element 1 |
| 2 | 6.076 | 0.34 | air |  |
| 3 | 10.228 | 0.82 | 1.6968 / 55.5 | element 2 |
| 4 | -111.251 | 0.05 | air |  |
| 5 | 5.021 | 1.04 | 1.6968 / 55.5 | element 3 |
| 6 | 106.013 | d6 | air |  |
| 7 | 19.187 | 0.18 | 1.7725 / 49.6 | element 4 |
| 8 | 1.428 | 0.67 | air |  |
| 9 | -3.407 | 0.16 | 1.6968 / 55.5 | element 5 |
| 10 | 2.528 | 0.23 | air |  |
| 11 | 2.928 | 0.54 | 1.84666 / 23.8 | element 6 |
| 12 | 39.425 | d12 | air |  |
| 13 | infinity | 0.34 | air | stop |
| 14 | 7.108 | 0.79 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -2.671 | 0.05 | air |  |
| 16 | -2.281 | 0.23 | 1.60342 / 38 | element 8 |
| 17 | -3.766 | d17 | air |  |
| 18 | 4.943 | 0.18 | 1.84666 / 23.8 | element 9 |
| 19 | 2.241 | 0.77 | 1.51633 / 64.2 | element 10 |
| 20 | -4.945 | 0.23 | air |  |
| 21 | 52.382 | 0.43 | 1.51633 / 64.2 | element 11 |
| 22 | -6.768 | 1.13 | air |  |
| 23 | infinity | 1.13 | 1.51633 / 64.2 | filter or cover plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 9.8e-09 | -3.34036E-03 | 1.57821E-04 | 1.56948E-04 | 2.20559E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 5.69 | mm | 0.0228 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 12.32 | mm | 0.0493 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to the focal length 1 at the wide end.
- Published a second time with the same numbers in US5754346A.
- Misprint: the text prints the radius -2.881 for surface 16, in the twin patent US5754346A too.
  With -2.281 the three focal lengths follow within 0.3 % and the light meets in one point. A search
  of all single wrong digits gives this one only.
- The table was read by an AI from the text of the patent and traced before it was taken.
