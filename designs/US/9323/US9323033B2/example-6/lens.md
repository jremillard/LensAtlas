# Camera lens, 18 elements, 1 mm, f/1.96

- lens: US9323033B2/example-6
- source: US9323033B2
- example: Example 6, TABLE-US-00016 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.96
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 18
elements and 4 aspheric surfaces. The focal length is 1 mm at f/1.96, with a half field of 37.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.6533 | 0.43 | 1.80518 / 25.42 | element 1 |
| 2 | 12.707 | 1.79 | 1.497 / 81.54 | element 2 |
| 3 | -61.8851 | 0.02 | air |  |
| 4 | 15.5377 | 1 | 1.497 / 81.54 | element 3 |
| 5 | 172.2196 | 0.02 | air |  |
| 6 | 8.4167 | 0.99 | 1.804 / 46.58 | element 4 |
| 7 | 20.8615 | 0.22 | air |  |
| 8 | 16.7927 | 0.19 | 2.001 / 29.13 | element 5 |
| 9 | 1.9101 | 0.79 | air |  |
| 10 | -9.142 | 0.18 | 2.001 / 29.13 | element 6 |
| 11 | 7.1243 | 0.16 | air |  |
| 12 | 3.7179 | 1.17 | 1.80809 / 22.76 | element 7 |
| 13 | -2.2616 | 0.18 | 1.883 / 40.76 | element 8 |
| 14 | 30.7448 | 8.11 | air |  |
| 15 | infinity | 0.89 | air | stop |
| 16 | 8.4219 | 0.67 | 1.80809 / 22.76 | element 9 |
| 17 | -3.7026 | 0.16 | 1.91082 / 35.25 | element 10 |
| 18 | 116.8565 | 0.64 | air |  |
| 19 | -5.2669 | 0.16 | 1.6398 / 34.47 | element 11 |
| 20 | -14.7788 | 0.12 | air |  |
| 21 | 8.1884 | 0.59 | 1.58313 / 59.46 | element 12, asphere |
| 22 | -5.4223 | 0.36 | air | asphere |
| 23 | 102.1949 | 0.16 | 1.95906 / 17.47 | element 13 |
| 24 | 7.1814 | 2.63 | air |  |
| 25 | 7.0589 | 0.8 | 1.59282 / 68.62 | element 14 |
| 26 | -4.28 | 0.16 | 1.95375 / 32.32 | element 15 |
| 27 | -8.7545 | 0.09 | air |  |
| 28 | 9.3534 | 0.51 | 1.58313 / 59.46 | element 16, asphere |
| 29 | -8.9692 | 0.34 | air | asphere |
| 30 | -27.8336 | 0.16 | 2.001 / 29.13 | element 17 |
| 31 | 3.4229 | 0.68 | 1.8 / 29.84 | element 18 |
| 32 | -11.6626 | 0.93 | air |  |
| 33 | infinity | 1.3 | 1.51633 / 64.14 |  |
| 34 | infinity | 4.14 | 1.60342 / 38.03 |  |
| 35 | infinity | 0.331037 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 21 | -1.081446274 | -3.7414589E-05 | 6.9466365E-03 | -2.7665709E-02 | 2.8001635E-02 | 1.8828571E-02 | -4.7625939E-02 | 7.8475381E-03 |
| 22 | -3.6259744 | -1.6379415E-04 | 4.5673982E-03 | -1.8911256E-02 | 3.2892284E-02 | -6.2516488E-02 | 1.175828E-01 | -1.1576431E-01 |
| 28 | -51.786853 | 4.4460876E-05 | 5.2346044E-03 | 4.232106E-03 | -7.3091134E-03 | 1.1436289E-02 | -1.7834948E-02 | 8.9752848E-03 |
| 29 | -2.8732401 | 4.9815364E-07 | -1.6489111E-03 | 3.152458E-03 | 9.7204921E-04 | -3.3195851E-03 | -2.5435681E-03 | 4.8232902E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 21 | 2.603817E-02 | -1.0444674E-02 | -5.7171109E-03 | 2.9564117E-04 | 4.8333013E-03 | -1.1894426E-03 | -1.2789976E-03 |
| 22 | 1.3821414E-02 | 6.2433525E-02 | -4.3165139E-02 | 8.0494608E-03 | 6.6243254E-04 | -2.9766993E-03 | 2.4432497E-03 |
| 28 | 3.4816087E-03 | 4.9415646E-06 | -4.9839068E-03 | -9.4404739E-05 | 2.8420702E-03 | 1.1211471E-03 | -3.2776619E-03 |
| 29 | -1.6394516E-03 | 7.7927502E-04 | -4.481816E-04 | -6.8141096E-04 | 2.6211922E-04 | 6.019636E-04 | -5.5497359E-04 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 21 | -4.890398E-04 | 1.4963817E-03 | -7.3339792E-04 | 1.1513801E-04 |
| 22 | 1.8807987E-03 | -3.168072E-03 | 1.4165056E-03 | -2.1724401E-04 |
| 28 | 1.6325578E-03 | -1.1574334E-04 | -1.2068112E-04 | 2.6292862E-05 |
| 29 | 2.2937687E-04 | -7.8494733E-05 | 2.3745724E-05 | -3.4508759E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
