# Camera lens, 4 elements, 12.53 mm, f/3.2

- lens: US12044824B2/example-5
- source: US12044824B2
- example: Example 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.53
- f_number: 3.2
- half_field_deg: 12.33
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by an unnamed owner from the patent "Optical lens assembly and photographing module".
It has 4 elements and 8 aspheric surfaces. The focal length is 12.53 mm at f/3.2, with a half field
of 12.33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 3.2 (focal length divided by entrance pupil diameter).
- Half field: 12.33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.185 | 2.219 | 1.54 / 56 | element 1, asphere |
| 2 | -20.332 | 0.015 | air | asphere |
| 3 | infinity | 0.291 | air | stop |
| 4 | 19.255 | 2.147 | 1.66 / 20.37 | element 2, asphere |
| 5 | 8.873 | 0.485 | air | asphere |
| 6 | 8.611 | 1.179 | 1.54 / 56 | element 3, asphere |
| 7 | 2.707 | 0.403 | air | asphere |
| 8 | 16.449 | 2.443 | 1.54 / 56 | element 4, asphere |
| 9 | -17.518 | 0.749 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.20 | filter or cover glass |
| 11 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.5133 | -1.1443E-03 | -3.8845E-04 | -3.2641E-07 | -4.5596E-07 | -2.1935E-07 | 0 | 0 |
| 2 | 112.1 | -8.4367E-03 | 3.0221E-03 | -6.1763E-04 | 7.3314E-05 | 6.649E-06 | 0 | 0 |
| 4 | 87.432 | -2.9873E-03 | 3.2988E-03 | -6.7119E-04 | 4.4376E-05 | 0 | 0 | 0 |
| 5 | -65.006 | 1.0491E-02 | 4.1503E-03 | -1.344E-03 | 1.9066E-04 | -4.1246E-05 | 6.5378E-06 | 0 |
| 6 | -89.215 | -1.6225E-02 | 4.0956E-03 | -1.9003E-03 | 6.3204E-05 | -9.8689E-06 | -5.4519E-06 | 2.6996E-06 |
| 7 | -4.1668 | -1.1197E-02 | 9.3753E-03 | -5.6353E-03 | 1.4149E-03 | -1.8265E-04 | 1.2577E-05 | 1.4566E-06 |
| 8 | -77.356 | -7.3363E-03 | 5.0996E-03 | -2.8643E-03 | 7.0702E-04 | -9.9242E-05 | 8.255E-06 | 2.9139E-07 |
| 9 | 59.547 | -2.3201E-03 | 5.6418E-04 | -1.0888E-04 | -2.5467E-05 | 2.1084E-05 | -3.6229E-06 | 2.4714E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.53 | mm | 0.234 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.20, 1.544 for 1.54 / 56
  the focal length is 12.58 mm and the rays meet; with the printed ones it is 12.75 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
- Rays in the inner 85 percent of the aperture meet within 5.2 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
