# Camera lens, 10 elements, 37.451 mm, f/2.1

- lens: US9671594B2/example-8
- source: US9671594B2
- example: Example 8, TABLE-US-00015 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 37.451
- f_number: 2.1
- half_field_deg: 21.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 37.451 mm at f/2.1, with a half field of
21.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.48425 | 2.55 | 1.883 / 40.76 | element 1 |
| 2 | 312.4615 | 0.1 | air |  |
| 3 | 28.44767 | 3.765 | 1.755 / 52.32 | element 2 |
| 4 | infinity | 0.925 | 1.89286 / 20.36 | element 3 |
| 5 | 72.9009 | 3.472 | air |  |
| 6 | -179.64329 | 1.01 | 1.89286 / 20.36 | element 4 |
| 7 | -34.12124 | 0.8 | 1.80518 / 34.44 | element 5 |
| 8 | 20.74707 | 8.21 | air |  |
| 9 | infinity | 3.897 | air | stop |
| 10 | 67.2576 | 3.018 | 1.61881 / 63.85 | element 6, asphere |
| 11 | -23.69999 | 0.225 | air | asphere |
| 12 | -19.6845 | 4.385 | 1.7725 / 49.6 | element 7 |
| 13 | -10.33059 | 0.86 | 1.60342 / 38.03 | element 8 |
| 14 | 21.58841 | 7.318 | 1.7725 / 49.6 | element 9 |
| 15 | -21.58841 | 5.512 | air |  |
| 16 | -14.87038 | 1.25 | 1.51633 / 64.06 | element 10, asphere |
| 17 | -63.11483 | 8.794 | air | asphere |
| 18 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 19 | infinity | 4.347 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 10 | -1.04748686 | -1.2643757E-18 | 1.0861366E-04 | -8.4520205E-05 | -4.0382583E-05 | 5.4862691E-05 | -1.8548288E-05 | 7.1904074E-07 |
| 11 | -0.54007933 | -1.6447749E-18 | 1.3642742E-04 | -1.8315531E-05 | -1.4752156E-04 | 1.3194725E-04 | -4.3615088E-05 | 2.5432606E-06 |
| 16 | -2.6703883 | -1.9493628E-18 | -2.5988647E-04 | 2.7055432E-04 | -1.1145064E-04 | 1.3088787E-05 | 2.9935587E-06 | -8.8653431E-07 |
| 17 | 9.635854 | -3.1677145E-18 | -5.3853036E-06 | 6.7743739E-05 | -2.2873322E-05 | 2.2238254E-08 | 9.7674643E-07 | -3.6780663E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 10 | 1.0273036E-06 | -2.3209762E-07 | 2.3263051E-10 | 6.826898E-09 | -9.6610597E-10 | -1.0773819E-11 | 1.8361776E-11 |
| 11 | 1.9712946E-06 | -3.940534E-07 | -2.7268032E-08 | 1.330231E-08 | -2.2666293E-10 | -2.281067E-10 | 1.2408057E-11 |
| 16 | 7.4595429E-09 | 1.8805937E-08 | -1.4435296E-09 | -1.6166339E-10 | 2.3633113E-11 | 8.1183899E-14 | -1.4708306E-13 |
| 17 | -3.5471226E-08 | 3.4859011E-09 | 5.0526092E-10 | -7.5632122E-11 | -2.8646862E-12 | 7.473561E-13 | -5.0485949E-16 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 10 | -1.8742444E-12 | -3.827612E-14 | 1.8367683E-14 | -9.0674763E-16 |
| 11 | 2.0954418E-12 | -1.6023227E-13 | -8.2114748E-15 | 7.4848916E-16 |
| 16 | 6.7434703E-15 | 1.9896247E-16 | -2.8463452E-17 | 8.5380305E-19 |
| 17 | -3.7482821E-15 | 8.0824288E-17 | 7.8332297E-18 | -2.782506E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 37.451 | mm | 0.15 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
