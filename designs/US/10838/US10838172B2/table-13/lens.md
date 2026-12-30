# Miniature camera lens, 6 elements, 6.71 mm, f/2.8

- lens: US10838172B2/table-13
- source: US10838172B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.71
- f_number: 2.8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly,
device, and image forming method". It has 6 elements and 12 aspheric surfaces. The focal length is
6.71 mm at f/2.8, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.429 | 0.805 | 1.534 / 55.7 | element 1, asphere |
| 2 | 35.806 | 0.03 | air | asphere |
| 3 | 13.624 | 0.19 | 1.658 / 21.5 | element 2, asphere |
| 4 | 2.720 | 0.314 | air | asphere |
| 5 | 51.725 | 0.225 | 1.534 / 55.7 | element 3, asphere |
| 6 | 67.112 | 0.244 | air | asphere |
| 7 | infinity | 0.782 | air | stop |
| 8 | 22.346 | 0.19 | 1.551 / 52.9 | element 4, asphere |
| 9 | 3.513 | 1.221 | air | asphere |
| 10 | -5.152 | 0.19 | 1.547 / 56.1 | element 5, asphere |
| 11 | 7.129 | 0.069 | air | asphere |
| 12 | 9.218 | 0.759 | 1.658 / 21.5 | element 6, asphere |
| 13 | 130.445 | 0.03 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0268 | 6.46E-03 | -5.85E-03 | 1.73E-02 | -1.35E-02 | 6.13E-03 | 0 | 0 |
| 2 | 0 | 5.87E-02 | -6.3E-02 | 1.06E-01 | -7.14E-02 | 1.67E-02 | 2.14E-04 | 0 |
| 3 | 112 | 3.98E-02 | -2.86E-02 | 8.59E-02 | -6.5E-02 | 1.59E-02 | 2.15E-03 | 0 |
| 4 | 0.531 | 6.61E-02 | -3.08E-01 | 2.1E+00 | -6.2E+00 | 1.03E+01 | -8.83E+00 | 3.18E+00 |
| 5 | -56700 | 3.2E-03 | 4.94E-03 | 5.44E-03 | 1.6E-04 | -4.95E-03 | 7.18E-12 | 0 |
| 6 | -76000 | -1.15E-03 | 5.33E-03 | 7.77E-04 | -1.07E-02 | -5.52E-11 | -8.41E-12 | 0 |
| 8 | 0 | -2.97E-01 | 2.01E-02 | 1.07E-01 | 4.19E-02 | -4.11E-01 | 5.25E-01 | -2.19E-01 |
| 9 | -11.6 | -2.29E-01 | 1.14E-01 | -1.68E-02 | -1.46E-03 | 1.07E-02 | -5.13E-03 | 0 |
| 10 | 4.83 | -8.54E-03 | -2.11E-02 | -2.86E-03 | 1.64E-03 | 7.09E-04 | -1.64E-04 | 0 |
| 11 | -44.1 | -1.99E-02 | -5.58E-03 | -1.48E-03 | 4.1E-04 | 4.42E-05 | -1.9E-05 | 0 |
| 12 | -72.1 | -7.59E-02 | 6.26E-02 | -2.85E-02 | 7.54E-03 | -1.15E-03 | 9.52E-05 | -3.37E-06 |
| 13 | -1.29E+26 | -1.36E-01 | 7.7E-02 | -2.35E-02 | 3.92E-03 | -3.25E-04 | 1.02E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.71 | mm | 0.0268 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 7.2 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
