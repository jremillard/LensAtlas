# Miniature camera lens, 6 elements, 3.301 mm, f/2.09

- lens: US9575291B2/example-3
- source: US9575291B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.301
- f_number: 2.09
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
3.301 mm at f/2.09, with a half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.44472 | 0.484 | 1.54492 / 55.89 | element 1, asphere |
| 2 | 3.92957 | 0.104 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 2.94226 | 0.258 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 1.64288 | 0.168 | air | asphere |
| 6 | 5.02484 | 0.393 | 1.54492 / 55.89 | element 3, asphere |
| 7 | -5.42333 | 0.307 | air | asphere |
| 8 | -2.31943 | 0.549 | 1.54492 / 55.89 | element 4, asphere |
| 9 | -1.08371 | 0.08 | air | asphere |
| 10 | -6.76526 | 0.367 | 1.63351 / 23.63 | element 5, asphere |
| 11 | -13.02313 | 0.103 | air | asphere |
| 12 | 2.88825 | 0.327 | 1.54492 / 55.89 | element 6, asphere |
| 13 | 0.94712 | 0.457 | air | asphere |
| 14 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.341 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.70848933 | -1.6107454E-01 | 3.9739985E+00 | -2.9868749E+01 | 1.2483768E+02 | -2.9798523E+02 | 3.4963684E+02 | 2.8300824E+01 |
| 2 | 1.4046294 | 2.6737602E-01 | -6.2882862E+00 | 5.0929468E+01 | -2.4532614E+02 | 7.4445634E+02 | -1.3820086E+03 | 1.32436E+03 |
| 4 | 6.8535949 | -2.7351678E-01 | -3.1025971E+00 | 2.3779367E+01 | -9.8802679E+01 | 2.3279027E+02 | -2.4880736E+02 | -7.3076999E+01 |
| 5 | -25.705885 | 4.9873777E-01 | -2.6791367E+00 | 1.6308759E+01 | -7.7197565E+01 | 2.1624004E+02 | -3.5877279E+02 | 3.5486278E+02 |
| 6 | 5.3190351 | -6.0242472E-01 | 6.6433671E+00 | -4.1910004E+01 | 1.7602055E+02 | -5.6396329E+02 | 1.4011849E+03 | -2.477885E+03 |
| 7 | 15.438218 | -8.5743042E-01 | 8.7539177E+00 | -3.6956814E+01 | 6.5715061E+01 | 1.8333272E+01 | -3.0596972E+02 | 6.0214674E+02 |
| 8 | -4.1748716 | -1.8322002E-01 | 4.0621129E+00 | -2.5327231E+01 | 6.5728088E+01 | -3.3599619E+01 | -2.2644134E+02 | 5.6295745E+02 |
| 9 | -4.1381201 | 6.5140578E-01 | -5.1371909E+00 | 9.0933419E+00 | 1.4126895E+01 | -9.0767968E+01 | 1.7565992E+02 | -1.6707261E+02 |
| 10 | -16.491483 | 4.0276181E-01 | -2.4083873E+00 | 1.3991552E+00 | 1.1537214E+01 | -3.1638798E+01 | 3.3380514E+01 | -4.9675366E+00 |
| 11 | -3.5461013 | -7.2888717E-01 | 2.3210609E+00 | -4.6937544E+00 | 4.0105519E+00 | 2.4209967E+00 | -7.9421288E+00 | 5.5389913E+00 |
| 12 | 0.1384393 | -1.1300006E+00 | 1.3268868E+00 | -8.9365591E-01 | 8.1307962E-01 | -4.4146087E-01 | -3.4096598E-01 | 6.3422337E-01 |
| 13 | -6.1997503 | 6.5631462E-01 | -4.585635E+00 | 1.1078307E+01 | -1.4489565E+01 | 1.1255513E+01 | -5.0994207E+00 | 1.202947E+00 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 1 | -5.9778657E+02 | 4.9181379E+02 | 4.1565457E+02 | -9.9974859E+02 | 6.7643986E+02 | -1.649927E+02 |
| 2 | 1.8593726E+00 | -1.3205825E+03 | 8.0822438E+02 | 7.003995E+02 | -1.0236281E+03 | 3.4778453E+02 |
| 4 | 3.2924587E+02 | 3.999708E+02 | -1.856214E+03 | 2.3454397E+03 | -1.3681204E+03 | 3.1673759E+02 |
| 5 | -2.0429716E+02 | 6.6820661E+01 | -7.2107231E-01 | -3.9017331E+01 | 4.2212362E+01 | -1.4346471E+01 |
| 6 | 2.5870717E+03 | -5.3428175E+02 | -2.4144334E+03 | 3.3404304E+03 | -1.8976975E+03 | 4.1936607E+02 |
| 7 | -6.0770172E+02 | 4.4023209E+02 | -4.0320491E+02 | 3.9422313E+02 | -2.2803033E+02 | 5.3272713E+01 |
| 8 | -3.7673077E+02 | -5.1624778E+02 | 1.2615224E+03 | -1.1082321E+03 | 4.7542568E+02 | -8.2980507E+01 |
| 9 | 6.0197387E+01 | 2.6655248E+01 | -3.1334318E+01 | 6.3953179E+00 | 2.336112E+00 | -8.5049297E-01 |
| 10 | -2.4271069E+01 | 2.4832331E+01 | -8.4825079E+00 | -1.0073793E+00 | 1.4015841E+00 | -2.652286E-01 |
| 11 | 5.6191843E-01 | -2.9739312E+00 | 1.7162059E+00 | -3.5428976E-01 | -1.3431361E-02 | 1.092623E-02 |
| 12 | -2.7198216E-01 | -1.0686813E-01 | 1.7463124E-01 | -8.7286747E-02 | 2.1473708E-02 | -2.1908682E-03 |
| 13 | -1.5278599E-01 | 6.980156E-02 | -2.5358602E-02 | -6.2341988E-03 | 5.0080153E-03 | -7.3690557E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.301 | mm | 0.0132 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.936 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
