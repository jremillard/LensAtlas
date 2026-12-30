# Camera lens, 6 elements

- lens: US12181634B2/example-12
- source: US12181634B2
- example: Example 12, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens assembly". It has 6
elements with 11 aspheric surfaces. The patent prints no focal length; the table gives 1.838 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.6994 behind surface 2, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.4328 | 0.4488 | 1.54 / 55.7 | element 1, asphere |
| 2 | 2.466425 | 0.7635 | air | asphere |
| 3 | 2.77208 | 0.6542 | 1.55 / 56.1 | element 2, asphere |
| 4 | -1.62574 | 0.2245 | air | asphere |
| 5 | -5.65594 | 0.2396 | 1.65 / 20.4 | element 3, asphere |
| 6 | 5.516029 | 0.089 | air | asphere |
| 7 | 5.790858 | 0.3414 | 1.55 / 56.1 | element 4, asphere |
| 8 | 3.574752 | 0.1799 | air | asphere |
| 9 | 2.246711 | 0.8749 | 1.55 / 56.1 | element 5, asphere |
| 10 | -1.40784 | 0.262 | air | asphere |
| 11 | 0.605712 | 0.2324 | 1.65 / 20.4 | element 6, asphere |
| 12 | 0.372462 | 0.4167 | air | conic |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.2675 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -95 | 2.8663E-01 | -2.703E-01 | 2.9325E-01 | -2.3588E-01 | 1.2922E-01 | -4.0839E-02 | 5.2974E-03 |
| 2 | 6.9369 | 2.6575E-01 | 1.0051E+00 | -6.5955E+00 | 2.1937E+01 | -4.0519E+01 | 4.0489E+01 | -1.7194E+01 |
| 3 | -18.9452 | 6.0938E-02 | -1.3877E+00 | 8.7706E+00 | 2.9233E+01 | -1.1738E+03 | 9.5561E+03 | -3.7862E+04 |
| 4 | 3.1168 | -3.968E-01 | 3.5883E+00 | -3.7022E+01 | 2.421E+02 | -1.015E+03 | 2.707E+03 | -4.4435E+03 |
| 5 | 38.4936 | -2.1207E-01 | -2.2017E+00 | 2.1645E+01 | -1.1974E+02 | 4.1922E+02 | -9.3004E+02 | 1.2676E+03 |
| 6 | -28.2269 | -8.2534E-02 | -1.6847E-01 | 1.0352E+00 | -3.1945E+00 | 6.8652E+00 | -9.0503E+00 | 6.5315E+00 |
| 7 | -95 | -1.4119E-01 | 8.1612E-01 | -3.6774E+00 | 1.077E+01 | -2.0482E+01 | 2.5602E+01 | -2.0244E+01 |
| 8 | -30.9255 | -1.9123E-01 | 2.5948E-02 | -9.1478E-01 | 4.1279E+00 | -8.6458E+00 | 1.0623E+01 | -7.6467E+00 |
| 9 | -2.4044 | 2.356E-01 | -8.8925E-01 | 1.609E+00 | -2.0192E+00 | 1.6144E+00 | -7.7633E-01 | 2.1059E-01 |
| 10 | -0.4631 | 4.1441E-01 | -3.2832E-01 | 3.17E-01 | -4.8072E-01 | 4.9662E-01 | -2.9587E-01 | 1.0153E-01 |
| 11 | -7.229 | 4.293E-02 | -8.9662E-01 | 1.7372E+00 | -2.0753E+00 | 1.5753E+00 | -7.453E-01 | 2.1154E-01 |
| 12 | -3.6764 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 7.5487E+04 | -6.0862E+04 |
| 4 | 4.0914E+03 | -1.6212E+03 |
| 5 | -9.6739E+02 | 3.1619E+02 |
| 6 | -1.939E+00 | -2.341E-02 |
| 7 | 9.1199E+00 | -1.7734E+00 |
| 8 | 2.9571E+00 | -4.7352E-01 |
| 9 | -2.749E-02 | 9.9526E-04 |
| 10 | -1.8726E-02 | 1.4355E-03 |
| 11 | -3.2838E-02 | 2.1379E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.2675 | mm | 0.037 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 1.838 mm follows from the table.
