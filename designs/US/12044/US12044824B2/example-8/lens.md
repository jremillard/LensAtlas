# Miniature camera lens, 4 elements, 7.61 mm, f/3.4

- lens: US12044824B2/example-8
- source: US12044824B2
- example: Example 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.61
- f_number: 3.4
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by an unnamed owner from the patent "Optical lens assembly and photographing
module". It has 4 elements and 8 aspheric surfaces. The focal length is 7.61 mm at f/3.4, with a
half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 3.4 (focal length divided by entrance pupil diameter).
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.742 | 1.903 | 1.54 / 56 | element 1, asphere |
| 2 | -32.035 | 0.262 | air | asphere |
| 3 | infinity | 0.085 | air | stop |
| 4 | 15.931 | 1.803 | 1.66 / 20.37 | element 2, asphere |
| 5 | 5.561 | 0.226 | air | asphere |
| 6 | 2.200 | 0.999 | 1.54 / 56 | element 3, asphere |
| 7 | 1.835 | 0.172 | air | asphere |
| 8 | 12.075 | 0.999 | 1.66 / 20.37 | element 4, asphere |
| 9 | -85.549 | 1.662 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.20 | filter or cover glass |
| 11 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.4216 | -4.9592E-03 | -2.2853E-03 | -3.3316E-04 | 2.1578E-05 | -1.2996E-05 | 0 | 0 |
| 2 | 602.6 | -2.0597E-02 | -1.1068E-03 | -1.1442E-03 | 8.6726E-04 | 1.0308E-04 | 0 | 0 |
| 4 | 137.53 | 6.8602E-03 | 9.4815E-04 | -4.2875E-03 | 8.7833E-04 | 0 | 0 | 0 |
| 5 | -112.73 | 2.2762E-02 | 1.6598E-02 | 2.7453E-03 | -6.6723E-04 | -6.1132E-04 | 1.2011E-06 | 0 |
| 6 | -12.094 | -4.4891E-02 | 7.7084E-03 | 2.2965E-03 | -3.365E-04 | -5.0041E-04 | -2.0815E-04 | -5.7838E-05 |
| 7 | -5.4493 | -4.6837E-02 | 6.2303E-03 | -5.2626E-03 | 1.3274E-03 | -2.8733E-04 | -1.9688E-05 | -8.257E-07 |
| 8 | -188.33 | -3.8483E-04 | 6.092E-03 | -3.3898E-03 | 7.8709E-04 | -8.7256E-05 | 8.7897E-06 | -6.5551E-06 |
| 9 | 966.59 | 1.6191E-03 | 3.0625E-03 | 4.673E-04 | 5.3937E-05 | 1.7622E-07 | -1.081E-05 | 4.9233E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.61 | mm | 0.162 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.5456 for 1.54 / 56, 1.6671 for 1.66 / 20.37
  the focal length is 7.661 mm and the rays meet; with the printed ones it is 7.759 mm. These finer
  indices are calculated from the printed focal lengths of the single lenses.
