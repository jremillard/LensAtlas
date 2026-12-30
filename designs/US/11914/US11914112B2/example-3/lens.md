# Miniature camera lens, 6 elements, 4.75 mm, f/1.6

- lens: US11914112B2/example-3
- source: US11914112B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 1.6
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 14 aspheric surfaces. The focal length is 4.75 mm at f/1.6, with a half field of 39.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.6 (focal length divided by entrance pupil diameter).
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3728 | air | stop |
| 2 | 2.0695 | 0.5133 | 1.544 / 55.86 | element 1, asphere |
| 3 | 3.3852 | 0.1434 | air | asphere |
| 4 | 3.0760 | 0.6514 | 1.544 / 55.86 | element 2, asphere |
| 5 | -71.5347 | 0.0324 | air | asphere |
| 6 | 241.8758 | 0.22 | 1.661 / 20.37 | element 3, asphere |
| 7 | 4.5000 | 0.4268 | air | asphere |
| 8 | 5.6055 | 0.3116 | 1.661 / 20.37 | element 4, asphere |
| 9 | 7.5550 | 0.4923 | air | asphere |
| 10 | -8.6513 | 0.4232 | 1.535 / 55.66 | element 5, asphere |
| 11 | -2.6257 | 0.0316 | air | asphere |
| 12 | infinity | 0.45 | 1.661 / 20.37 | filter or cover glass, asphere |
| 13 | infinity | 0.3232 | air | asphere |
| 14 | 15.3104 | 0.5 | 1.535 / 55.66 | element 6, asphere |
| 15 | 1.8126 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 17 | infinity | 0.576 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.9434789 | -1.061367E-02 | 3.034698E-02 | -1.04924E-01 | 1.567821E-01 | -1.388508E-01 | 6.92151E-02 | -1.777868E-02 | 1.833891E-03 |
| 3 | -19.33237 | 6.440275E-03 | -8.213866E-02 | 7.033553E-02 | -2.388811E-02 | -6.218423E-03 | 1.071256E-02 | -4.034217E-03 | 4.930967E-04 |
| 4 | -12.62369 | 1.478432E-02 | -8.668202E-02 | 1.256776E-01 | -1.248753E-01 | 1.080923E-01 | -5.952147E-02 | 1.74447E-02 | -2.133891E-03 |
| 5 | 0 | -4.969667E-02 | -3.401601E-03 | 1.565348E-01 | -3.143928E-01 | 2.881146E-01 | -1.40113E-01 | 3.54317E-02 | -3.718537E-03 |
| 6 | 0 | -4.509565E-02 | 6.456708E-02 | 8.334343E-02 | -2.92364E-01 | 2.93385E-01 | -1.39531E-01 | 3.236286E-02 | -2.884823E-03 |
| 7 | 0.2241514 | -3.000095E-02 | 1.479593E-01 | -2.879932E-01 | 4.403529E-01 | -4.930071E-01 | 3.545269E-01 | -1.407356E-01 | 2.36403E-02 |
| 8 | 0.8952513 | -9.933715E-02 | 8.788337E-02 | -2.094179E-01 | 3.020337E-01 | -2.447E-01 | 1.017899E-01 | -1.692173E-02 | 0 |
| 9 | -0.1014138 | -8.893441E-02 | 7.16185E-02 | -1.651191E-01 | 1.956632E-01 | -1.262305E-01 | 4.19746E-02 | -5.479198E-03 | 0 |
| 10 | 3.394563 | -2.024279E-02 | 1.137753E-01 | -1.671283E-01 | 9.188784E-02 | -2.308781E-02 | 1.655025E-03 | 1.849862E-04 | 0 |
| 11 | -6.078759 | 1.627193E-02 | 1.144877E-01 | -2.196053E-01 | 1.487496E-01 | -4.960324E-02 | 8.276478E-03 | -5.542113E-04 | 0 |
| 12 | 0 | 7.145853E-02 | -4.50134E-02 | -5.846686E-02 | 5.679771E-02 | -2.020163E-02 | 3.347438E-03 | -2.148888E-04 | 0 |
| 13 | 0 | 6.432511E-02 | -8.124917E-02 | 2.954763E-02 | -5.36188E-03 | 4.98383E-04 | -1.883239E-05 | 0 | 0 |
| 14 | 4.150653 | -1.448534E-01 | 3.544736E-02 | -1.399683E-03 | -6.460925E-04 | 1.132658E-04 | -7.460089E-06 | 1.788885E-07 | 0 |
| 15 | -8.353354 | -8.162864E-02 | 2.746317E-02 | -6.541535E-03 | 1.113813E-03 | -1.310477E-04 | 8.967279E-06 | -2.557794E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19.
- Field: the patent also prints the image height 3.93 mm.
