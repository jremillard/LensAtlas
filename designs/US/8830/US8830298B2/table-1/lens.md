# Miniature camera lens, 5 elements, 0.95 mm, f/2

- lens: US8830298B2/table-1
- source: US8830298B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.95
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ricoh Company, Ltd. from the patent "Wide-angle lens and imaging
apparatus using the same". It has 5 elements and 6 aspheric surfaces. The focal length is 0.95 mm at
f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.520 | 1 | 1.8350 / 42.9 | element 1 |
| 2 | 3.581 | 1.78 | air |  |
| 3 | 3.242 | 0.85 | 1.5327 / 56.7 | element 2, asphere |
| 4 | 0.650 | 0.82 | air | asphere |
| 5 | 2.291 | 1.61 | 1.5840 / 30.8 | element 3, asphere |
| 6 | 4.625 | 0.1 | air | asphere |
| 7 | infinity | 0.05 | air | stop |
| 8 | 3.981 | 1.18 | 1.4970 / 81.6 | element 4 |
| 9 | -1.422 | 1.1 | air |  |
| 10 | 3.159 | 1.52 | 1.5327 / 56.7 | element 5, asphere |
| 11 | -4.561 | 0.775 | air | asphere |
| 12 | infinity | 0.4 | 1.5163 / 64.1 | filter or cover glass |
| 13 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -2.974281 | -4.1192E-02 | 5.065E-03 | -2E-04 |
| 4 | -1.770286 | -2.16903E-01 | -1.5592E-02 | -1.6246E-02 |
| 5 | -0.09114 | -1.9677E-02 | -5.351E-03 | -1.061E-03 |
| 6 | 4.364467 | 1.25059E-01 | -1.64217E-01 | 2.40824E-01 |
| 10 | -1.841657 | 1.9348E-02 | -1.2266E-02 | -2.5E-04 |
| 11 | -1.055434 | 1.63871E-01 | -6.2138E-02 | 6.209E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.95 | mm | 0.00882 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
