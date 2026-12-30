# Wide-angle lens, 6 elements, 1.32 mm, f/1.85

- lens: US10042143B2/example-6
- source: US10042143B2
- example: Example 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.32
- f_number: 1.85
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 1.32 mm at f/1.85, with a half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.85 (focal length divided by entrance pupil diameter).
- Half field: 80 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.010 | 3.319 | 1.515 / 56.5 | element 1, asphere |
| 2 | 264.705 | 2.993 | air | asphere |
| 3 | 3.027 | 2.5 | 1.544 / 55.9 | element 2, asphere |
| 4 | 0.687 | 4.027 | air | asphere |
| 5 | 4.655 | 2.32 | 1.633 / 23.4 | element 3, asphere |
| 6 | -21.012 | 1.09 | air | asphere |
| 7 | infinity | 0.015 | air | stop |
| 8 | 3.695 | 0.97 | 1.515 / 56.5 | element 4, asphere |
| 9 | -1.560 | 0.05 | air | asphere |
| 10 | -1.625 | 0.4 | 1.650 / 21.5 | element 5, asphere |
| 11 | infinity | 0.354 | air | asphere |
| 12 | 2.133 | 2.5 | 1.515 / 56.5 | element 6, asphere |
| 13 | -1.905 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.409 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.9304 | 5.0202E-04 | -1.0419E-05 | 1.1305E-07 | -7.59E-10 | 3.1527E-12 | -7.417E-15 |
| 2 | -1 | 1.4333E-03 | 1.4273E-05 | -1.8068E-06 | 6.3509E-08 | -1.2163E-09 | 1.3419E-11 |
| 3 | -2.1834 | -2.732E-03 | 8.9588E-05 | -6.3144E-06 | 2.0457E-07 | -2.9061E-09 | 1.5658E-11 |
| 4 | -2.0383 | 3.8555E-02 | -1.2016E-02 | 9.2398E-03 | -2.8599E-03 | 3.4535E-04 | -1.4886E-05 |
| 5 | -1.8164 | 8.4349E-03 | 1.1506E-03 | -5.1212E-04 | 1.2024E-04 | -1.2161E-05 | -1.3436E-06 |
| 6 | 88.999 | 1.2739E-02 | -3.5421E-03 | 9.7646E-04 | -5.7451E-04 | 1.8288E-04 | -2.8773E-05 |
| 8 | -6.8119 | 8.4494E-03 | -5.8183E-03 | -1.0234E-01 | 2.4617E-01 | 4.6361E-01 | 0 |
| 9 | -6.5576 | -1.2189E-01 | -1.1773E-01 | 1.9474E-01 | -2.7826E-01 | 2.1327E-01 | 0 |
| 10 | -8.5938 | -1.984E-01 | 1.2784E-01 | -1.2323E-01 | -1.8879E-03 | 1.5087E-01 | 0 |
| 11 | -1 | -1.043E-01 | 1.5515E-01 | -1.4775E-01 | 9.673E-02 | -3.2914E-02 | 0 |
| 12 | -11.32 | 1.0463E-02 | -4.5253E-03 | 1.5909E-03 | -6.2303E-04 | 1.2091E-04 | 0 |
| 13 | -1.57428 | 5.3833E-02 | -8.2898E-03 | 2.3777E-03 | -6.0349E-04 | 6.2784E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.32 | mm | 0.0111 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 1.7 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
