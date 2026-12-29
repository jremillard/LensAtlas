# Miniature camera lens, 5 elements, 3.882 mm

- lens: US9575290B2/example-6
- source: US9575290B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.882
- f_number: 2.42
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.882 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.27528 | 0.54 | 1.54488 / 54.87 | element 1, asphere |
| 2 | 17.52644 | 0.02 | air | asphere |
| 3 | infinity | 0.067 | air | stop |
| 4 | -5.23056 | 0.241 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 6.18832 | 0.254 | air | asphere |
| 6 | 2.89865 | 0.241 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 3.61999 | 0.545 | air | asphere |
| 8 | -5.84879 | 0.419 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -11.5853 | 0.268 | air | asphere |
| 10 | 1.53794 | 0.576 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.20494 | 0.528 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.339 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.26566761 | 5.2928584E-03 | -3.3371606E-01 | 3.5893523E+00 | -1.6386436E+01 | 5.2042609E+01 | -1.3576637E+02 | 2.6162685E+02 |
| 2 | 12.014267 | 2.9996957E-04 | -4.318448E-01 | 4.1491127E+00 | -1.6779846E+01 | -6.9187365E+00 | 3.7390129E+02 | -1.8225134E+03 |
| 4 | -4.4126539 | 3.3237119E-03 | -1.9231106E-01 | 1.1077077E+00 | -2.4798328E+00 | 1.230762E+01 | -7.808831E+01 | 2.6212804E+02 |
| 5 | 11.109343 | -1.3982881E-03 | 5.4770443E-02 | -7.0125347E-01 | 1.3621662E+00 | 2.8697444E+01 | -2.2141462E+02 | 7.2113093E+02 |
| 6 | -9.7144481 | -1.2931758E-02 | 6.4043141E-02 | -4.7485709E+00 | 3.6356814E+01 | -1.5019428E+02 | 3.3013431E+02 | -2.8444528E+02 |
| 7 | 4.5907113 | -1.2075402E-03 | -1.7054951E-01 | -7.3059192E-01 | 2.9551266E+00 | -4.5579361E+00 | -1.9269084E+00 | 1.6327067E+01 |
| 8 | 14.218008 | 2.635777E-01 | -4.3393102E+00 | 3.1856702E+01 | -1.1905975E+02 | 2.3320709E+02 | -2.1365593E+02 | 7.1371164E+01 |
| 9 | 14.087769 | 8.4030778E-04 | -3.6266662E-01 | 3.7164328E-01 | 4.1383409E-01 | -9.1172249E-01 | 4.4883558E-01 | -2.4557562E-01 |
| 10 | -11.1431 | -5.6092813E-03 | -3.0429758E-01 | -1.035314E-01 | 6.7032388E-01 | -3.727191E-01 | -4.679674E-01 | 7.1134577E-01 |
| 11 | -5.9526045 | 8.0300657E-04 | -1.941334E-01 | 6.6352658E-02 | 8.7668614E-02 | -2.421898E-02 | -8.1032367E-02 | 4.3418689E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -2.3328347E+02 | -2.0292305E+02 | 6.4878389E+02 | -2.9874068E+02 | -4.8703897E+02 | 6.0738972E+02 | -1.9910645E+02 |
| 2 | 4.6465835E+03 | -6.5087558E+03 | 3.0636326E+03 | 5.138791E+03 | -9.9352025E+03 | 6.8404387E+03 | -1.7782544E+03 |
| 4 | -3.9745136E+02 | 1.7610824E+02 | -1.6265093E+02 | 1.4120754E+03 | -2.8410957E+03 | 2.3125789E+03 | -6.9517849E+02 |
| 5 | -1.075618E+03 | 2.524178E+02 | 1.0690867E+03 | -1.9044238E+02 | -2.3864484E+03 | 2.7535589E+03 | -9.5381254E+02 |
| 6 | -2.8413345E+02 | 9.31054E+02 | -8.9877491E+02 | 4.732448E+02 | -3.5450938E+02 | 3.2623456E+02 | -1.2076154E+02 |
| 7 | -2.5758964E+01 | 3.0707011E+01 | -3.2716768E+01 | 1.2185509E+01 | 1.7746431E+01 | -1.9563625E+01 | 5.3681402E+00 |
| 8 | -2.0014948E+02 | 6.3711011E+02 | -7.2127615E+02 | 4.1418491E+02 | -5.2513497E+02 | 9.8703633E+02 | -9.6138398E+02 |
| 9 | 4.5482745E-01 | -2.7730934E-01 | -5.6145707E-02 | 9.4111029E-02 | 8.0538571E-03 | -4.9425494E-02 | 4.4128382E-02 |
| 10 | -3.2300603E-01 | 1.6780416E-02 | 3.5494158E-02 | -1.4955387E-02 | 5.3641983E-04 | 3.1022216E-03 | -1.0620467E-03 |
| 11 | 2.8178473E-02 | -3.0861787E-02 | 7.4102151E-03 | 8.6209064E-04 | -4.0276287E-04 | -6.543446E-05 | 1.0638051E-04 |

| surface | A17 | A18 | A19 |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 |
| 8 | 4.6540754E+02 | -1.0154652E+02 | 6.0007748E+00 |
| 9 | -2.511366E-02 | 7.3308275E-03 | -7.03515E-04 |
| 10 | -3.1244662E-04 | 2.212698E-04 | -3.13009E-05 |
| 11 | -8.5803586E-05 | 3.1488458E-05 | -4.0515E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.882 | mm | 0.0155 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.006 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
