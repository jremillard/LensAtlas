# Miniature camera lens, 6 elements, 3.275 mm, f/1.91

- lens: US9575291B2/example-1
- source: US9575291B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.275
- f_number: 1.91
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
3.275 mm at f/1.91, with a half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.209 | air | stop |
| 2 | 1.42704 | 0.497 | 1.54492 / 55.89 | element 1, asphere |
| 3 | 3.91025 | 0.201 | air | asphere |
| 4 | 2.99087 | 0.257 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 1.63228 | 0.167 | air | asphere |
| 6 | 4.90903 | 0.398 | 1.54492 / 55.89 | element 3, asphere |
| 7 | -5.42276 | 0.301 | air | asphere |
| 8 | -2.40302 | 0.554 | 1.54492 / 55.89 | element 4, asphere |
| 9 | -1.11073 | 0.078 | air | asphere |
| 10 | -7.01947 | 0.343 | 1.63351 / 23.63 | element 5, asphere |
| 11 | -13.62767 | 0.095 | air | asphere |
| 12 | 2.92056 | 0.346 | 1.54492 / 55.89 | element 6, asphere |
| 13 | 0.96383 | 0.457 | air | asphere |
| 14 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.70892706 | -3.593874E-03 | 1.0832572E+00 | -6.2951475E+00 | 1.9711817E+01 | -2.9920383E+01 | 1.2383019E+00 | 7.2093851E+01 |
| 3 | 1.2291287 | 1.1154774E+00 | -2.6940563E+01 | 2.4952227E+02 | -1.2482325E+03 | 3.5719958E+03 | -5.3755641E+03 | 1.9123458E+03 |
| 4 | 7.0166398 | -1.3573465E-02 | -6.6629397E+00 | 4.0437554E+01 | -1.182353E+02 | 1.0733791E+02 | 3.7457465E+02 | -1.3192375E+03 |
| 5 | -25.96766 | 7.2037691E-01 | -5.3956831E+00 | 2.9485346E+01 | -1.0408151E+02 | 1.8688072E+02 | -3.4468505E+01 | -5.0425731E+02 |
| 6 | 5.5998985 | -3.7470694E-02 | -9.5560919E-01 | 1.1020192E+01 | -6.5423678E+01 | 1.9684735E+02 | -2.4669553E+02 | -1.7621543E+02 |
| 7 | 15.332575 | -1.2570126E+00 | 1.5404792E+01 | -8.3155552E+01 | 2.4149825E+02 | -3.8341311E+02 | 2.664919E+02 | 3.3579353E+01 |
| 8 | -4.1820226 | 1.1850895E-01 | -4.4981328E-01 | -3.2288375E-01 | 6.276729E+00 | -2.9743919E+01 | 8.4205997E+01 | -1.4729673E+02 |
| 9 | -4.1411862 | 4.8887051E-01 | -5.3022467E+00 | 1.5883737E+01 | -2.1325836E+01 | 3.465645E+00 | 3.3145801E+01 | -5.3331338E+01 |
| 10 | -16.943875 | 1.0810146E-01 | -1.9494714E+00 | 4.5461387E+00 | -4.2637523E+00 | -7.5840579E-01 | 8.8949431E+00 | -1.5420676E+01 |
| 11 | 0.2274103 | -1.2466683E+00 | 7.370432E+00 | -2.5888506E+01 | 5.2165471E+01 | -5.9698876E+01 | 3.344901E+01 | 4.6103772E-02 |
| 12 | 0.166342 | -1.0472862E+00 | 1.0893303E+00 | -3.2960595E-01 | -9.5349161E-04 | -2.2319852E-02 | -9.9775766E-03 | 6.5384177E-02 |
| 13 | -6.4002525 | 8.84955E-01 | -5.6087037E+00 | 1.3450091E+01 | -1.7717382E+01 | 1.3637285E+01 | -5.4739464E+00 | 2.8391953E-01 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -1.012327E+02 | 4.8284695E+00 | 1.2706174E+02 | -1.4557758E+02 | 7.0102371E+01 | -1.2931974E+01 |
| 3 | 5.8949986E+03 | -5.4571986E+03 | -8.9179468E+03 | 2.0076965E+04 | -1.4482658E+04 | 3.8038341E+03 |
| 4 | 1.3532879E+03 | 9.5708627E+02 | -4.0353899E+03 | 4.5368981E+03 | -2.398514E+03 | 5.0761322E+02 |
| 5 | 8.5389835E+02 | -1.7965167E+02 | -1.067011E+03 | 1.4699788E+03 | -8.2589776E+02 | 1.7976178E+02 |
| 6 | 1.0158114E+03 | -1.3081221E+03 | 5.1269265E+02 | 3.7757666E+02 | -4.4193791E+02 | 1.2535116E+02 |
| 7 | 4.3704757E+01 | -6.5332766E+02 | 1.0613826E+03 | -7.8490105E+02 | 2.8345251E+02 | -3.9499014E+01 |
| 8 | 1.5610196E+02 | -9.0820583E+01 | 1.814912E+01 | 6.2813731E+00 | -2.2168472E+00 | -3.3268066E-01 |
| 9 | 4.0093718E+01 | -1.7989326E+01 | 8.212328E+00 | -5.2612224E+00 | 2.2281669E+00 | -3.6255349E-01 |
| 10 | 1.5809963E+01 | -1.1063627E+01 | 5.6650186E+00 | -2.1193115E+00 | 5.0844911E-01 | -5.5816216E-02 |
| 11 | -8.930954E+00 | -7.9075632E-01 | 6.7711186E+00 | -4.5265685E+00 | 1.2988061E+00 | -1.4439323E-01 |
| 12 | -4.5102217E-02 | 5.6834266E-03 | 4.5051275E-03 | -1.5178767E-03 | 6.0854448E-05 | 1.5057969E-05 |
| 13 | 6.3900826E-01 | -1.0938408E-01 | -1.2171529E-01 | 6.9010345E-02 | -1.456639E-02 | 1.1538507E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.275 | mm | 0.0131 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.919 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
- Surface 1: the program had read the number of the example and the focal length as its radius and
  thickness. The patent prints a plane stop with the distance -0.209.
