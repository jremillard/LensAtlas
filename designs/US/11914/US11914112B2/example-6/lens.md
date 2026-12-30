# Miniature camera lens, 6 elements, 4.75 mm, f/1.5

- lens: US11914112B2/example-6
- source: US11914112B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.75
- f_number: 1.5
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 14 aspheric surfaces. The focal length is 4.75 mm at f/1.5, with a half field of 39.1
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
- F-number 1.5 (focal length divided by entrance pupil diameter).
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3906 | air | stop |
| 2 | 2.0490 | 0.5105 | 1.544 / 55.86 | element 1, asphere |
| 3 | 2.6416 | 0.1004 | air | asphere |
| 4 | 2.3801 | 0.7135 | 1.544 / 55.86 | element 2, asphere |
| 5 | 21.1520 | 0.03 | air | asphere |
| 6 | 32.6634 | 0.2308 | 1.671 / 19.48 | element 3, asphere |
| 7 | 4.6083 | 0.3984 | air | asphere |
| 8 | 5.8125 | 0.3218 | 1.671 / 19.48 | element 4, asphere |
| 9 | 8.0153 | 0.5455 | air | asphere |
| 10 | -9.4848 | 0.4695 | 1.535 / 55.66 | element 5, asphere |
| 11 | -2.5279 | 0.0542 | air | asphere |
| 12 | infinity | 0.4 | 1.661 / 20.37 | filter or cover glass, asphere |
| 13 | infinity | 0.2009 | air | asphere |
| 14 | 8.6270 | 0.48 | 1.535 / 55.66 | element 6, asphere |
| 15 | 1.6107 | 0.4 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 17 | infinity | 0.5402 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.9750302 | -2.384875E-03 | -2.06595E-02 | 4.381408E-02 | -8.079461E-02 | 8.544281E-02 | -5.830022E-02 | 2.471488E-02 | -5.750494E-03 | 5.540787E-04 |
| 3 | -19.55119 | 5.697526E-02 | -2.015709E-01 | 2.800827E-01 | -3.309133E-01 | 3.095938E-01 | -1.954395E-01 | 7.638912E-02 | -1.663145E-02 | 1.536609E-03 |
| 4 | -9.736985 | 4.000033E-02 | -1.304553E-01 | 2.38949E-01 | -4.013344E-01 | 5.002538E-01 | -3.79496E-01 | 1.680704E-01 | -4.036768E-02 | 4.066065E-03 |
| 5 | 0 | -1.050058E-01 | 2.13248E-01 | -3.595121E-01 | 5.325768E-01 | -6.176027E-01 | 4.641987E-01 | -2.048512E-01 | 4.795002E-02 | -4.576784E-03 |
| 6 | 0 | -1.05737E-01 | 3.016323E-01 | -4.453393E-01 | 5.455151E-01 | -5.646294E-01 | 3.963026E-01 | -1.592878E-01 | 3.141388E-02 | -2.072926E-03 |
| 7 | 2.279627 | -2.733259E-02 | 1.12278E-01 | -2.307943E-02 | -3.266476E-01 | 8.311421E-01 | -1.071945E+00 | 7.93167E-01 | -3.156417E-01 | 5.257192E-02 |
| 8 | -4.690107 | -9.354906E-02 | 7.987486E-02 | -1.991423E-01 | 2.919072E-01 | -2.495017E-01 | 1.101499E-01 | -1.930015E-02 | 0 | 0 |
| 9 | -0.2407197 | -8.544646E-02 | 7.610593E-02 | -1.771664E-01 | 2.114299E-01 | -1.4217E-01 | 4.956697E-02 | -6.751261E-03 | 0 | 0 |
| 10 | -0.4037057 | -2.394763E-02 | 1.070787E-01 | -1.629105E-01 | 1.138702E-01 | -4.569561E-02 | 9.465648E-03 | -7.429063E-04 | 0 | 0 |
| 11 | -5.467008 | 5.686192E-02 | -8.094019E-02 | 4.578826E-02 | -1.657618E-02 | 4.600627E-03 | -9.132977E-04 | 8.34582E-05 | 0 | 0 |
| 12 | 0 | 1.430008E-01 | -2.353096E-01 | 1.358042E-01 | -4.708597E-02 | 9.999184E-03 | -1.154015E-03 | 5.47225E-05 | 0 | 0 |
| 13 | 0 | 1.115204E-01 | -1.753555E-01 | 9.700517E-02 | -3.033602E-02 | 5.516556E-03 | -5.349903E-04 | 2.128087E-05 | 0 | 0 |
| 14 | 6.104675 | -2.268265E-01 | 1.005901E-01 | -2.222446E-02 | 2.684135E-03 | -1.630619E-04 | 3.148502E-06 | 6.130299E-08 | 0 | 0 |
| 15 | -8.869353 | -1.155683E-01 | 5.73891E-02 | -1.713826E-02 | 3.099353E-03 | -3.349846E-04 | 1.972444E-05 | -4.820834E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.75 | mm | 0.019 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.6 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19.
- Field: the patent also prints the image height 3.93 mm.
