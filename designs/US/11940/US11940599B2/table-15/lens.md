# Telephoto lens, 7 elements, 19.36 mm, f/4.841

- lens: US11940599B2/table-15
- source: US11940599B2
- example: Table 15, TABLE-US-00015 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.36
- f_number: 4.841
- half_field_deg: 7.568
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 7 elements and 10 aspheric surfaces. The focal length is 19.36 mm at f/4.841, with a half
field of 7.568 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number 4.841 (focal length divided by entrance pupil diameter).
- Half field: 7.568 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.6 | 1.722 / 29.500 | element 1 |
| 2 | infinity | 2.6 | 1.722 / 29.500 | element 2 |
| 3 | infinity | 1.1 | air |  |
| 4 | 3.4313 | 1.8523 | 1.536 / 55.656 | element 3, asphere |
| 5 | -15.6313 | 0.0753 | air | asphere |
| 6 | -25.2389 | 0.3 | 1.667 / 20.353 | element 4, asphere |
| 7 | 18.8339 | 0.2082 | air | asphere |
| 8 | -10.2055 | 0.3 | 1.645 / 23.528 | element 5, asphere |
| 9 | 5.4763 | 0.1464 | air | asphere |
| 10 | 6.9389 | 0.96 | 1.667 / 20.353 | element 6, asphere |
| 11 | -11.2674 | 0.4686 | air | asphere |
| 12 | -2.5067 | 0.5853 | 1.536 / 55.656 | element 7, asphere |
| 13 | -4.7160 | 3 | air | asphere |
| 14 | infinity | 0.21 | 1.518 / 64.197 | filter or cover glass |
| 15 | infinity | 9.1716 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | 0.181 | 1.41E-15 | -7.68E-15 | 1.64E-14 | -1.84E-14 | 1.21E-14 | -4.79E-15 | 1.13E-15 | -1.46E-16 | 7.91E-18 |
| 5 | 31.3 | 7.81E-03 | -1.58E-03 | 1.4E-04 | 4.92E-06 | -1.77E-06 | 1.27E-07 | -4.11E-09 | 5.95E-11 | -2.72E-13 |
| 6 | 25.1 | 1.09E-02 | 6.17E-03 | -9.74E-03 | 5.68E-03 | -1.89E-03 | 3.65E-04 | -3.77E-05 | 1.61E-06 | -1.72E-09 |
| 7 | 59 | 1.06E-02 | 1.97E-02 | -2.47E-02 | 1.19E-02 | -3.32E-03 | 6.4E-04 | -1.36E-04 | 2.99E-05 | -3.04E-06 |
| 8 | -1.61 | 3.45E-02 | -8.07E-03 | -1.08E-02 | 7.8E-03 | -2.3E-03 | 3.61E-04 | -3.14E-05 | 1.4E-06 | -2.47E-08 |
| 9 | 10.7 | 3.02E-02 | -2.44E-02 | 6.83E-03 | -9.5E-04 | 7.03E-05 | -2.4E-06 | -4.78E-09 | 2.7E-09 | -5.49E-11 |
| 10 | 18 | -3.2E-03 | -5.1E-03 | 3.11E-03 | -2.73E-03 | 1.14E-03 | -3.2E-04 | 6.28E-05 | -7.09E-06 | 3.29E-07 |
| 11 | 36.2 | -1.85E-14 | 1.98E-13 | -8.29E-13 | 1.84E-12 | -2.44E-12 | 1.98E-12 | -9.73E-13 | 2.63E-13 | -3.02E-14 |
| 12 | -0.375 | 2.93E-02 | -2.55E-03 | 2.28E-04 | -1.39E-05 | 5.45E-07 | -1.38E-08 | 2.18E-10 | -2.44E-12 | 6.3E-14 |
| 13 | 2.57 | 2.71E-02 | -1.22E-03 | 2.84E-05 | -3.89E-07 | 3.28E-09 | -1.79E-11 | 3.68E-13 | -7.63E-14 | 7.9E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.36 | mm | 0.0774 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 28 micrometers (rms). Rays at the edge of
  the full aperture do not meet: the aspheric terms are printed with few digits or the aperture is
  smaller in use.
- Table 23 prints the F-number, the full field and the image height 2.60. The 91.15 degrees there
  are the angle 2θ of the prism, not the field.
