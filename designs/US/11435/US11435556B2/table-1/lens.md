# Miniature camera lens, 6 elements, 6.445 mm, f/2.6

- lens: US11435556B2/table-1
- source: US11435556B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.445
- f_number: 2.6
- half_field_deg: 22.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 6.445 mm at f/2.6, with a half field of
22.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.555 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.556 | air | stop in the patent, stop |
| 2 | 1.531 | 0.577 | 1.5264 / 76.86 | 1 in the patent, element 1, asphere |
| 3 | 5.184 | 0.055 | air | 2 in the patent, asphere |
| 4 | 3.603 | 0.556 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 8.162 | 0.123 | air | 4 in the patent, asphere |
| 6 | -13.33 | 0.23 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 6.389 | 0.264 | air | 6 in the patent, asphere |
| 8 | 9.968 | 0.23 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 2.501 | 0.77 | air | 8 in the patent, asphere |
| 10 | 63.707 | 0.335 | 1.661 / 20.53 | 9 in the patent, element 5, asphere |
| 11 | -12.167 | 1.219 | air | 10 in the patent, asphere |
| 12 | -3.076 | 0.609 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | -10.766 | 0.392 | air | 12 in the patent, asphere |
| 14 | infinity | 0.2 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.125 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.50781 | 2.1486E-04 | 1.4677E-02 | -1.3472E-02 | 8.8067E-03 | 1.8782E-03 | -1.0885E-03 | -9.961E-04 |
| 3 | 2.4517 | 1.4649E-02 | 5.7226E-02 | 2.2471E-02 | -5.0488E-03 | -1.3003E-02 | -1.4693E-02 | 8.1742E-03 |
| 4 | 4.3207 | 2.9515E-02 | 8.0031E-02 | 1.0147E-02 | -8.2861E-03 | -1.1337E-02 | -1.1203E-02 | 4.0379E-03 |
| 5 | 24.234 | -2.1144E-02 | -2.2113E-02 | 1.9843E-02 | -8.6229E-03 | -1.9406E-02 | 2.277E-02 | -8.2509E-03 |
| 6 | -482.14 | -1.1763E-02 | 1.0151E-01 | -6.723E-02 | 2.0588E-02 | 9.8419E-02 | -1.397E-01 | 6.5557E-02 |
| 7 | -460 | 1.8008E-01 | -1.4266E-01 | 2.5494E-01 | 4.7342E-01 | -8.8335E-01 | 3.5832E-01 | 2.6149E-01 |
| 8 | 89.551 | -3.2692E-01 | 1.1015E-01 | 4.1641E-01 | -7.7895E-01 | -1.1348E-01 | 1.2963E+00 | -1.1012E+00 |
| 9 | -17.579 | -1.0864E-01 | 1.5219E-01 | -2.6652E-02 | -6.2423E-02 | -1.3714E-02 | 1.0825E-04 | 2.2444E-02 |
| 10 | 89.625 | -5.5395E-02 | -4.4782E-03 | 2.3626E-02 | -4.6383E-03 | -1.877E-03 | 8.7557E-04 | -1.8434E-04 |
| 11 | -16.297 | -5.21E-02 | 5.3599E-03 | 3.3305E-03 | 2.1914E-03 | 9.192E-05 | -3.4607E-04 | 3.0756E-06 |
| 12 | -0.16082 | -6.9184E-02 | 2.7189E-02 | -4.0178E-03 | -2.7485E-04 | 3.4958E-04 | -5.9541E-05 | 2.6755E-06 |
| 13 | -8.5036 | -1.1705E-01 | 4.294E-02 | -1.0459E-02 | 9.8146E-04 | 2.2398E-04 | -8.2659E-05 | 7.8517E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.445 | mm | 0.0258 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.555 deg | 2.628 | mm | 0.0526 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
