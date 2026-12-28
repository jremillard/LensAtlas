# Miniature camera lens, 6 elements, 3.362 mm, f/1.99

- lens: US9575291B2/example-2
- source: US9575291B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.362
- f_number: 1.99
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
3.362 mm at f/1.99, with a half field of 36.9 degrees.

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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.223 | air | stop |
| 2 | 1.46752 | 0.472 | 1.54492 / 55.89 | element 1, asphere |
| 3 | 4.12134 | 0.197 | air | asphere |
| 4 | 3.03562 | 0.266 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 1.6622 | 0.166 | air | asphere |
| 6 | 4.46854 | 0.399 | 1.54492 / 55.89 | element 3, asphere |
| 7 | -6.28219 | 0.288 | air | asphere |
| 8 | -2.2083 | 0.574 | 1.54492 / 55.89 | element 4, asphere |
| 9 | -1.14468 | 0.097 | air | asphere |
| 10 | -9.83406 | 0.374 | 1.63351 / 23.63 | element 5, asphere |
| 11 | -12.97615 | 0.088 | air | asphere |
| 12 | 3.05261 | 0.372 | 1.54492 / 55.89 | element 6, asphere |
| 13 | 0.95903 | 0.47 | air | asphere |
| 14 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.69500291 | -4.4734419E-01 | 6.2182925E+00 | -3.4099713E+01 | 1.0506392E+02 | -1.7584309E+02 | 8.4331708E+01 | 2.6322337E+02 |
| 3 | 1.7333925 | 2.1113033E-01 | -3.5618098E+00 | 2.0958971E+01 | -6.7101116E+01 | 1.084433E+02 | -1.9692981E+01 | -2.398938E+02 |
| 4 | 7.0849955 | 7.1987735E-01 | -2.1418808E+01 | 1.7438782E+02 | -7.630867E+02 | 1.8941912E+03 | -2.3681654E+03 | 1.9145556E+02 |
| 5 | -27.647248 | 9.6509686E-01 | -6.6400677E+00 | 3.2766691E+01 | -1.0133397E+02 | 1.6966196E+02 | -1.006872E+02 | -1.1293367E+02 |
| 6 | 6.8183421 | -7.8364925E-01 | 2.8022377E+00 | 1.8056377E+01 | -1.5873115E+02 | 4.5450999E+02 | -4.8808602E+02 | -2.4397948E+02 |
| 7 | 15.881567 | -3.0870964E+00 | 3.6030675E+01 | -1.9567032E+02 | 5.8780139E+02 | -9.4681056E+02 | 4.464511E+02 | 1.1680407E+03 |
| 8 | -4.4569566 | 3.7120381E-01 | -4.5714104E+00 | 2.1617432E+01 | -5.6016266E+01 | 7.3486986E+01 | -1.0958892E+01 | -1.0371764E+02 |
| 9 | -4.1450681 | -7.6025014E-01 | 2.7038335E+00 | -7.6914057E+00 | 1.4143127E+01 | -1.301395E+01 | 5.0610598E-01 | 1.1630117E+01 |
| 10 | -19.137086 | -2.6486312E-01 | 4.6903657E-01 | -9.5498206E-01 | 1.5871015E+00 | -1.9938111E+00 | 2.5010446E+00 | -3.0812348E+00 |
| 11 | -26.140305 | 1.5565164E-02 | -4.735855E-01 | 7.6110622E-01 | -7.5777251E-01 | 5.3410655E-01 | -1.9886728E-01 | 1.7794775E-01 |
| 12 | 0.2345214 | -6.5275103E-01 | -2.1550357E-01 | 1.9265659E+00 | -1.944416E+00 | -1.5243056E-01 | 2.0168102E+00 | -1.9224096E+00 |
| 13 | -6.3716257 | 6.5577267E-01 | -4.6609204E+00 | 1.1556511E+01 | -1.5251265E+01 | 1.110885E+01 | -3.0855533E+00 | -1.8006263E+00 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -5.8495752E+02 | 4.6766785E+02 | -3.0245315E+01 | -2.141947E+02 | 1.4403393E+02 | -3.0585214E+01 |
| 3 | 3.8407925E+02 | -1.1279342E+02 | -3.2725037E+02 | 4.503452E+02 | -2.4923281E+02 | 5.5522867E+01 |
| 4 | 3.3670372E+03 | -3.0601759E+03 | -2.0722778E+03 | 5.4841607E+03 | -3.7274767E+03 | 9.003E+02 |
| 5 | 1.7052325E+02 | 1.2535986E+02 | -4.5306893E+02 | 4.390694E+02 | -2.0238147E+02 | 3.8695868E+01 |
| 6 | 8.7049607E+02 | 2.6859768E+02 | -2.4165345E+03 | 2.9137016E+03 | -1.5343184E+03 | 3.1420561E+02 |
| 7 | -2.3208159E+03 | 1.3623066E+03 | 6.2118006E+02 | -1.3530975E+03 | 7.4478759E+02 | -1.4717049E+02 |
| 8 | 1.189106E+02 | 1.9945503E+01 | -1.5186438E+02 | 1.4275296E+02 | -5.9989845E+01 | 9.9721066E+00 |
| 9 | -1.2458599E+01 | 8.1328063E+00 | -6.5568686E+00 | 5.2537337E+00 | -2.3834795E+00 | 4.2866276E-01 |
| 10 | 2.5031344E+00 | -6.0426075E-01 | -7.9819712E-01 | 7.9829507E-01 | -2.9319535E-01 | 4.0458793E-02 |
| 11 | -3.9741154E-01 | 4.2956353E-01 | -2.4114121E-01 | 7.1686833E-02 | -9.6953617E-03 | 2.8817332E-04 |
| 12 | 9.0151414E-01 | -3.6601841E-01 | 2.6227657E-01 | -1.5892375E-01 | 4.9360376E-02 | -5.9881727E-03 |
| 13 | 2.1346104E+00 | -9.1405168E-01 | 1.8709158E-01 | -1.1287667E-02 | -1.810098E-03 | 2.1798064E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.362 | mm | 0.0134 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.955 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
