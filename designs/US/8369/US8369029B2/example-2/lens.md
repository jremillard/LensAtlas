# Miniature camera lens, 5 elements, 4.4 mm, f/2.95

- lens: US8369029B2/example-2
- source: US8369029B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 2.95
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.4 mm at f/2.95, with a
half field of 31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.95 (focal length divided by entrance pupil diameter).
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop |
| 2 | 1.569857 | 0.603 | 1.544 / 55.9 | element 1, asphere |
| 3 | 22.936248 | 0.278 | air | asphere |
| 4 | -8.520521 | 0.73 | 1.650 / 21.4 | element 2, asphere |
| 5 | 6.537925 | 0.43 | air | asphere |
| 6 | -13.992371 | 0.272 | 1.650 / 21.4 | element 3, asphere |
| 7 | -28.169268 | 0.153 | air | asphere |
| 8 | -3.004038 | 0.614 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.189474 | 0.51 | air | asphere |
| 10 | -4.650438 | 0.593 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.358114 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 13 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -7.38848 | 2.29846E-01 | -1.79577E-01 | 2.7165E-01 | -1.97846E-01 | 6.68855E-02 | 2.17661E-02 |
| 3 | -2 | 5.4505E-02 | 7.2173E-02 | -2.18939E-01 | 4.20281E-01 | -8.05981E-02 | -1.11609E-01 |
| 4 | -21.797 | 3.93122E-02 | -9.84031E-02 | 2.94058E-01 | -8.39057E-01 | 1.31077E+00 | -7.69226E-01 |
| 5 | 35.6321 | 4.21054E-02 | -7.09929E-02 | 1.34132E-01 | -3.29086E-01 | 3.63578E-01 | -1.54035E-01 |
| 6 | -1 | -7.64127E-02 | -1.88312E-01 | 3.9823E-01 | -4.37268E-01 | 1.60962E-01 | 0 |
| 7 | -1 | -7.89063E-02 | -1.08385E-01 | 1.2342E-01 | -6.39774E-02 | 1.87402E-02 | 0 |
| 8 | 2.76848 | 4.2979E-02 | 3.43932E-02 | -2.11215E-01 | 3.12515E-01 | -1.69117E-01 | 3.26241E-02 |
| 9 | -5.08879 | -1.05839E-01 | 1.31758E-01 | -1.14579E-01 | 6.70933E-02 | -1.75478E-02 | 1.39828E-03 |
| 10 | -26.6155 | -1.13495E-02 | -2.93976E-02 | 1.21378E-02 | -7.98197E-04 | -2.08022E-04 | 2.49826E-05 |
| 11 | -12.5474 | -4.28815E-02 | 1.19212E-02 | -5.78496E-03 | 1.55903E-03 | -2.08174E-04 | 1.10379E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.0176 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
