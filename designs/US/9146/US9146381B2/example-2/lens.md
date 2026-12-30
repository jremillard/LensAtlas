# Miniature camera lens, 6 elements, 4.22 mm, f/2.15

- lens: US9146381B2/example-2
- source: US9146381B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 2.15
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.22 mm at f/2.15, with a
half field of 39.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.15 (focal length divided by entrance pupil diameter).
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.221 | air | stop |
| 2 | 1.993 | 0.547 | 1.565 / 58.0 | element 1, asphere |
| 3 | 10.362 | 0.25 | air | asphere |
| 4 | -2.469 | 0.265 | 1.640 / 23.3 | element 2, asphere |
| 5 | -5.634 | 0.058 | air | asphere |
| 6 | 2.269 | 0.265 | 1.640 / 23.3 | element 3, asphere |
| 7 | 2.046 | 0.112 | air | asphere |
| 8 | 2.882 | 0.494 | 1.535 / 55.7 | element 4, asphere |
| 9 | 11.375 | 0.605 | air | asphere |
| 10 | -3.162 | 0.649 | 1.535 / 55.7 | element 5, asphere |
| 11 | -1.276 | 0.124 | air | asphere |
| 12 | 13.612 | 0.84 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.300 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.343 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -7.4974 | 9.892E-02 | -6.4528E-02 | 2.5042E-02 | -2.1703E-02 | 1.734E-02 | -1.1574E-02 |
| 3 | -11.374 | -5.6664E-02 | -6.9849E-03 | 1.2721E-02 | -4.0536E-03 | -3.3581E-02 | 2.0664E-02 |
| 4 | -11.322 | 3.7292E-02 | -1.3096E-02 | 3.8509E-02 | -5.1442E-02 | 6.6747E-03 | 1.0786E-02 |
| 5 | -18.051 | 8.7423E-02 | -2.2345E-02 | -1.4869E-02 | 2.9339E-02 | -4.5022E-02 | 1.5045E-02 |
| 6 | 1.4972 | -1.6718E-01 | 1.2722E-02 | -4.5662E-02 | 3.0391E-02 | -4.0869E-03 | -4.5185E-03 |
| 7 | 0 | -1.2299E-01 | -1.5802E-02 | 1.0887E-02 | 0 | 0 | 0 |
| 8 | -1.8842 | -1.8845E-02 | -3.0438E-03 | -1.8151E-03 | 1.3788E-03 | 1.4676E-03 | -1.1351E-03 |
| 9 | 0.26464 | 1.0015E-02 | -2.6715E-03 | 6.7644E-04 | -6.046E-04 | -5.7155E-04 | -3.2419E-05 |
| 10 | 2.6278 | 5.7178E-02 | -1.2552E-02 | -3.501E-02 | 3.0819E-02 | -1.0493E-02 | 1.548E-03 |
| 11 | -4.4774 | -5.4551E-02 | 3.6918E-02 | -2.9564E-02 | 9.4023E-03 | 2.0002E-04 | -2.7523E-04 |
| 12 | -1 | -7.767E-02 | -1.1718E-03 | 7.569E-03 | -1.7146E-03 | 1.3046E-04 | -1.7386E-07 |
| 13 | -6.1679 | 0 | 0 | 0 | 2.4935E-04 | 0 | 6.4668E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 6.1 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
