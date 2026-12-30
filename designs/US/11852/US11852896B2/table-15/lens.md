# Telephoto lens, 7 elements, 19.05 mm, f/3.81

- lens: US11852896B2/table-15
- source: US11852896B2
- example: Table 15, TABLE-US-00015 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.05
- f_number: 3.81
- half_field_deg: 11.55
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system and
camera module including the same". It has 7 elements and 10 aspheric surfaces. The focal length is
19.05 mm at f/3.81, with a half field of 11.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 3.81 (focal length divided by entrance pupil diameter).
- Half field: 11.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.5 | 1.723 / 29.5 | element 1 |
| 2 | infinity | 5.5 | 1.723 / 29.5 | element 2 |
| 3 | infinity | 3 | air |  |
| 4 | 5.76 | 2.842 | 1.537 / 55.7 | element 3, asphere |
| 5 | -11.62 | 0.47 | air | asphere |
| 6 | 24.95 | 0.783 | 1.621 / 26.0 | element 4, asphere |
| 7 | 4.03 | 0.706 | air | asphere |
| 8 | 87.90 | 1.347 | 1.679 / 19.2 | element 5, asphere |
| 9 | 76.43 | 0.167 | air | asphere |
| 10 | -7.28 | 0.681 | 1.642 / 23.9 | element 6, asphere |
| 11 | -5.88 | 0.1 | air | asphere |
| 12 | -4.17 | 0.55 | 1.571 / 37.4 | element 7, asphere |
| 13 | -4.46 | 1.02 | air | asphere |
| 14 | infinity | 0.11 | 1.519 / 64.2 | filter or cover glass |
| 15 | infinity | 10.777 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -1.08842 | 5E-04 | -1E-05 | 0 | 0 | 0 | 0 |
| 5 | 0 | 2.64E-03 | -1.19E-03 | 2.6E-04 | -3E-05 | 0 | 0 |
| 6 | 0 | 2.6E-04 | -2.57E-03 | 7.6E-04 | -1.3E-04 | 2E-05 | 0 |
| 7 | 0 | -2.99E-03 | -3.89E-03 | 1.88E-03 | -4.4E-04 | 6E-05 | 0 |
| 8 | 0 | -5.69E-03 | -4.86E-03 | 2.99E-03 | -7.4E-04 | 1E-04 | -1E-05 |
| 9 | 0 | -3.46E-03 | -1.35E-03 | -8.2E-04 | 7.6E-04 | -2.2E-04 | 3E-05 |
| 10 | 0 | -3.07E-03 | 1.074E-02 | -7.01E-03 | 2.35E-03 | -4.4E-04 | 5E-05 |
| 11 | 0 | -1.79E-02 | 1.333E-02 | -3.64E-03 | 3.4E-04 | 5E-05 | -2E-05 |
| 12 | 0 | -1.07E-03 | 2.07E-03 | 1.63E-03 | -1.09E-03 | 2.6E-04 | -3E-05 |
| 13 | 0 | 1.296E-02 | -4.4E-03 | 2.47E-03 | -8.9E-04 | 1.9E-04 | -3E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.05 | mm | 0.0762 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 22 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
