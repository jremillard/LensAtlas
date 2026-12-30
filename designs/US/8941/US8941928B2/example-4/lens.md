# Miniature camera lens, 6 elements, 4.535 mm, f/2.43

- lens: US8941928B2/example-4
- source: US8941928B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.535
- f_number: 2.43
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.535 mm at f/2.43, with a half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.43 (focal length divided by entrance pupil diameter).
- Half field: 37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.169 | air | stop |
| 2 | 1.8826 | 0.653 | 1.53391 / 55.89 | element 1, asphere |
| 3 | 16.7286 | 0.103 | air | asphere |
| 4 | 5.1365 | 0.35 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.2251 | 0.294 | air | asphere |
| 6 | 5.0361 | 0.558 | 1.53391 / 55.89 | element 3, asphere |
| 7 | 68.9726 | 0.4 | air | asphere |
| 8 | -6.6232 | 0.865 | 1.53391 / 55.89 | element 4, asphere |
| 9 | -1.3426 | 0.112 | air | asphere |
| 10 | -2.0771 | 0.45 | 1.63351 / 23.63 | element 5, asphere |
| 11 | -3.6313 | 0.24 | air | asphere |
| 12 | -79.5581 | 0.612 | 1.53391 / 55.89 | element 6, asphere |
| 13 | 1.5517 | 0.7 | air | asphere |
| 14 | infinity | 0.11 | 1.51633 / 64.14 | filter or cover glass |
| 15 | infinity | 0.095 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.486052 | -4.736959E-02 | 2.252655E-01 | -4.607237E-01 | 5.300326E-01 | -3.032658E-01 | 1.108685E-01 | -7.065496E-02 | 3.579819E-02 |
| 3 | 0 | -2.662826E-03 | -2.756643E-02 | 6.297201E-02 | -1.017412E-02 | -1.873208E-02 | -4.838716E-03 | 9.964282E-03 | -2.029884E-03 |
| 4 | -6.651138 | 3.397578E-02 | -2.902042E-01 | 6.539294E-01 | -9.684177E-01 | 9.609424E-01 | -6.113912E-01 | 2.133919E-01 | -3.767461E-02 |
| 5 | -20.86481 | 5.390472E-02 | -8.112521E-02 | 5.605883E-01 | -1.223993E+00 | 1.347544E+00 | -7.819827E-01 | 2.085289E-01 | -1.451134E-02 |
| 6 | 1.673968 | 3.098342E-02 | -1.016831E-01 | -8.043919E-02 | 5.436782E-01 | -8.070396E-01 | 5.278226E-01 | -1.244953E-01 | 4.69601E-04 |
| 7 | 0 | -1.873971E-01 | 9.102506E-01 | -2.690764E+00 | 4.788555E+00 | -5.589037E+00 | 4.235752E+00 | -1.922079E+00 | 3.997674E-01 |
| 8 | 5.933558 | -1.781659E-02 | 3.294899E-02 | 5.8141E-02 | -3.315773E-01 | 4.181951E-01 | -2.197509E-01 | 3.028683E-02 | 3.960866E-03 |
| 9 | -11.88113 | 2.83586E-01 | -3.907164E-01 | -8.241134E-02 | 2.807972E-01 | -1.288506E-01 | 4.630922E-02 | -2.274705E-02 | 4.71684E-03 |
| 10 | -38.58625 | 3.324405E-01 | -2.113678E-01 | -2.362586E-01 | 1.308282E-01 | 5.838513E-02 | -3.125027E-02 | -4.434849E-03 | 2.429582E-03 |
| 11 | -51.00001 | 1.990467E-01 | -1.208289E-01 | -1.238662E-01 | 5.794407E-02 | 2.489031E-02 | -1.048742E-02 | -1.555971E-03 | 6.344253E-04 |
| 12 | 0 | 1.716799E-01 | -4.884708E-01 | 2.66608E-01 | -4.286719E-03 | -4.425513E-02 | 2.133392E-02 | -5.242688E-03 | 5.568106E-04 |
| 13 | -7.18465 | 5.179683E-02 | -2.325857E-01 | 1.978766E-01 | -6.86746E-02 | 1.245139E-03 | 6.539876E-03 | -1.933594E-03 | 1.826361E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.535 | mm | 0.0181 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
