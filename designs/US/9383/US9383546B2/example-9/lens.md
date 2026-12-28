# Miniature camera lens, 6 elements, 4.122 mm, f/2.05

- lens: US9383546B2/example-9
- source: US9383546B2
- example: Example 9, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.122
- f_number: 2.05
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.122 mm at f/2.05, with a half field of 36.9 degrees.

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
| 1 | infinity | -0.125 | air | stop |
| 2 | 1.6453 | 0.645 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 36.04853 | 0.051 | air | asphere |
| 4 | 10.13029 | 0.261 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 2.80109 | 0.403 | air | asphere |
| 6 | -25.03799 | 0.445 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -49.23466 | 0.304 | air | asphere |
| 8 | -14.94731 | 0.397 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.59369 | 0.185 | air | asphere |
| 10 | -2.0316 | 0.262 | 1.6335 / 23.62 | element 5, asphere |
| 11 | -2.28221 | 0.468 | air | asphere |
| 12 | -25.0903 | 0.259 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 1.74576 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.507 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.027861 | -8.553116E-02 | 3.3638738E-01 | -4.7751554E-01 | 6.2514583E-01 | -2.9142188E+00 | 5.7161596E+00 | -2.8615237E-01 |
| 3 | -265.45323 | -1.8092804E-01 | -4.7089761E-01 | 1.7532693E+00 | -7.8943202E-01 | -8.9980526E-01 | -1.9761512E+00 | 3.6286207E+00 |
| 4 | -41.507395 | -3.0670005E-01 | 2.8790032E-03 | 8.0328662E-01 | 2.310121E-01 | -9.3042627E-01 | -6.478691E-01 | -2.1193714E-01 |
| 5 | -8.5266968 | -1.3235772E-01 | 2.3685511E-01 | 1.5739045E-01 | -1.6998169E-01 | -1.1599081E-01 | 1.2638747E-02 | 3.4815479E-01 |
| 6 | -495.16209 | -3.7313795E-01 | 1.0223264E+00 | -2.1036032E+00 | 4.2851951E-01 | 5.8153662E+00 | -1.1764583E+01 | 1.4174093E+01 |
| 7 | 60.598727 | -3.7013343E-01 | 7.6313574E-01 | -7.3659915E-01 | -1.2098438E+00 | 1.7549072E+00 | 2.2910838E+00 | -4.4005209E+00 |
| 8 | -2363.1787 | -1.3764826E-01 | 2.1250552E-01 | -1.5851047E-01 | 8.6701533E-01 | -2.4717001E+00 | 1.5441448E+00 | 2.5563569E+00 |
| 9 | -0.65682361 | -1.313577E-01 | 6.8089098E-01 | 2.369968E-02 | -3.9279524E+00 | 9.2029736E+00 | -7.7666643E+00 | -1.3366912E+00 |
| 10 | -3.9341626 | -2.5755288E-01 | 3.3329881E-01 | 5.5343963E-02 | -2.2998851E-01 | 9.984237E-03 | 1.5014468E-01 | -3.511497E-02 |
| 11 | -1.054204126 | -7.8919939E-02 | 2.2215004E-02 | 1.3622484E-01 | -8.6722744E-02 | -6.8479902E-03 | 1.4866642E-02 | 1.2070605E-02 |
| 12 | -40.873381 | -2.8769385E-01 | 1.1343406E-01 | 7.1556951E-02 | -4.7196098E-02 | 1.6275396E-02 | -1.0171099E-02 | 1.2654113E-03 |
| 13 | -6.6890365 | -2.4504499E-01 | 2.1469521E-01 | -7.4574471E-02 | 5.9187027E-03 | 3.467527E-03 | -2.9545469E-03 | 2.5373579E-03 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -1.0712806E+01 | 1.043935E+01 | -1.1785033E+00 | -9.153167E-01 | -1.5700272E+00 | 9.883646E-01 |
| 3 | 3.4403893E+00 | -6.8489139E+00 | -3.419835E+00 | 1.1712192E+01 | -7.7211057E+00 | 1.688935E+00 |
| 4 | 2.3903915E-01 | 5.3630829E+00 | -4.2300823E+00 | -6.0114535E+00 | 8.4207323E+00 | -2.7451974E+00 |
| 5 | -4.3003411E-01 | 3.3256012E-01 | -3.7033915E-01 | 4.1455165E-01 | -2.5897595E-01 | 6.4453427E-02 |
| 6 | -1.3526027E+01 | 2.2979443E+00 | 1.6682606E+01 | -2.0835985E+01 | 9.141976E+00 | -1.1514445E+00 |
| 7 | -1.4350057E-01 | 2.0924664E+00 | 2.7723677E+00 | -5.2460355E+00 | 2.6514252E+00 | -4.3215603E-01 |
| 8 | -4.1924946E+00 | 5.5550397E-01 | 2.578367E+00 | -1.4975358E+00 | -1.2127581E-01 | 1.8524285E-01 |
| 9 | 5.7098732E+00 | -1.522812E+00 | -1.6540391E+00 | 7.5222707E-01 | 1.593954E-01 | -9.33911E-02 |
| 10 | -7.1124802E-02 | 3.0585696E-02 | 8.5729579E-03 | -2.6069538E-03 | -2.3013101E-03 | 6.7427509E-04 |
| 11 | -1.4155534E-02 | 1.3152575E-03 | 2.2693758E-03 | -4.1816279E-04 | -1.7576159E-04 | 4.2477679E-05 |
| 12 | 4.1314499E-03 | -2.7632722E-03 | 3.8036371E-04 | 2.489638E-04 | -1.0802057E-04 | 1.2938439E-05 |
| 13 | -1.3601778E-03 | 3.2990103E-04 | 1.3360857E-05 | -2.6920494E-05 | 5.7898525E-06 | -4.1448367E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.122 | mm | 0.0165 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.045 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
