# Camera lens, 18 elements, 86.2 mm, f/1.44

- lens: US11061207B2/example-2
- source: US11061207B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 86.2
- f_number: 1.44
- half_field_deg: 17
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
18 elements and 2 aspheric surfaces. The focal length is 86.2 mm at f/1.44, with a half field of 17
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.7794 | 6.84 | 2.00069 / 25.46 | element 1 |
| 2 | 194.7827 | 1.27 | air |  |
| 3 | 232.9476 | 5.96 | 1.497 / 81.54 | element 2 |
| 4 | -312.7082 | 0.15 | air |  |
| 5 | -1135.7417 | 2.02 | 1.53172 / 48.84 | element 3 |
| 6 | 44.9983 | 6.37 | air |  |
| 7 | 127.2853 | 5.97 | 1.90043 / 37.37 | element 4 |
| 8 | -207.861 | 0.97 | air |  |
| 9 | -128.4314 | 1.79 | 1.74077 / 27.79 | element 5 |
| 10 | 48.2624 | 5.64 | 1.883 / 40.76 | element 6 |
| 11 | 97.8177 | 5 | air |  |
| 12 | infinity | 21.39 | air | stop |
| 13 | 118.3884 | 3.78 | 2.00069 / 25.46 | element 7 |
| 14 | 1218.4458 | 0.15 | air |  |
| 15 | 284.8631 | 12.03 | 1.497 / 81.54 | element 8 |
| 16 | -39.9779 | 1.57 | 1.69895 / 30.13 | element 9 |
| 17 | 113.5527 | 12.82 | air |  |
| 18 | -34.9997 | 1.69 | 1.51742 / 52.43 | element 10 |
| 19 | -124.7515 | 7.5 | 1.90043 / 37.37 | element 11 |
| 20 | -46.7505 | 0.5 | air |  |
| 21 | 122.4916 | 9.91 | 1.497 / 81.54 | element 12 |
| 22 | -81.8724 | 1.75 | air |  |
| 23 | 114.9877 | 12.68 | 1.497 / 81.54 | element 13 |
| 24 | -59.9139 | 1.75 | 1.76182 / 26.52 | element 14 |
| 25 | -209.8556 | 0.1 | air |  |
| 26 | 160.4854 | 6.18 | 2.00272 / 19.32 | element 15 |
| 27 | -155.379 | 0.15 | air |  |
| 28 | -494.9657 | 1.66 | 1.6727 / 32.1 | element 16 |
| 29 | 39.9962 | 4.01 | 1.788 / 47.37 | element 17 |
| 30 | 48.9622 | 5.21 | air |  |
| 31 | 55.6542 | 2.5 | 1.80139 / 45.45 | element 18, asphere |
| 32 | 42.8641 | 33.37 | air | asphere |
| 33 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 34 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 31 | 0 | -1.7005325E-05 | -3.4205951E-08 | 2.2271113E-09 | 2.1731201E-10 | 5.6710648E-12 | 3.4764702E-14 | -3.4782158E-15 |
| 32 | 0 | -1.6530846E-05 | -1.1980404E-07 | 9.5208632E-09 | 1.8365831E-10 | 1.9801103E-12 | 3.7272929E-15 | -1.8489128E-15 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 31 | -1.9117822E-16 | -6.037386E-18 | -1.0223829E-19 | 1.2480307E-21 | 1.9081074E-22 | 9.5601868E-24 | 3.1520699E-25 |
| 32 | -1.2011312E-16 | -5.1845529E-18 | -1.5884655E-19 | -2.4721467E-21 | 9.1781182E-23 | 1.029504E-23 | 5.4521815E-25 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 31 | 5.2728785E-27 | -2.0522128E-28 | -2.5151423E-29 |
| 32 | 1.749561E-26 | -8.4255795E-29 | -4.7008883E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 86.2 | mm | 0.345 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
