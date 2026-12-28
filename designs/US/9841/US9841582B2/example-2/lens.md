# Wide-angle lens, 6 elements, 3.13 mm, f/2.3

- lens: US9841582B2/example-2
- source: US9841582B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.13
- f_number: 2.3
- half_field_deg: 60.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 7 aspheric surfaces. The focal length is 3.13 mm at f/2.3, with a half field of
60.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.5732 | 1.5 | 1.755 / 52.32 | element 1 |
| 2 | 3.9583 | 1.9 | air |  |
| 3 | -8.4168 | 0.7766 | 1.53409 / 55.87 | element 2, asphere |
| 4 | 6.8498 | 0.9366 | air | asphere |
| 5 | 13.1042 | 4.6004 | 1.717 / 47.93 | element 3 |
| 6 | -5.033 | 0.15 | air |  |
| 7 | infinity | 1.1358 | air | stop |
| 8 | 4.5986 | 1.1077 | 1.6336 / 23.61 | element 4, asphere |
| 9 | 1.918 | 3.1308 | 1.53409 / 55.87 | element 5, asphere |
| 10 | -6.2822 | 0.314 | air | asphere |
| 11 | -8.629 | 1.0026 | 1.6336 / 23.61 | element 6, asphere |
| 12 | 503980.0784 | 3.2304 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -10.7540913 | -1.7534973E-15 | 3.5580053E-02 | -7.7142412E-02 | 8.1856901E-02 | -4.4011525E-02 | 1.0542915E-02 | 4.9937772E-04 |
| 4 | -0.07045477 | 1.2177192E-14 | 5.0800274E-02 | -1.2560385E-01 | 1.8990095E-01 | -1.6488037E-01 | 8.9999021E-02 | -2.7858418E-02 |
| 8 | -2.4033441 | 4.6479963E-17 | -9.1635164E-05 | -2.9042146E-03 | 1.5551424E-02 | -2.0362526E-02 | 1.0980104E-02 | -3.5480426E-04 |
| 9 | -2.0054871 | -8.0201587E-16 | 3.3504335E-02 | -7.851263E-02 | 5.8729902E-02 | 4.7084434E-02 | -9.1655619E-02 | 4.0970976E-02 |
| 10 | -0.6835947 | 1.9367763E-15 | -9.8210139E-02 | 2.6318123E-01 | -4.5327279E-01 | 4.6991786E-01 | -2.5327761E-01 | 2.4829528E-02 |
| 11 | -11.000009 | 9.5334139E-18 | -7.5756712E-02 | 1.7331125E-02 | 2.5276835E-02 | -3.545631E-03 | -1.332718E-02 | 9.822233E-04 |
| 12 | -7.8189221 | -1.4853883E-17 | -1.1915383E-02 | -3.4751604E-02 | 1.9314993E-02 | 2.8608992E-02 | -2.0323161E-02 | -9.5232831E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -9.104549E-04 | 1.8006624E-04 | 4.1271233E-06 | -6.6701399E-06 | 8.6814757E-07 | 3.1378525E-08 | -1.9071816E-08 |
| 4 | 5.0537789E-04 | 3.5494706E-03 | -1.2825593E-03 | 5.1570212E-05 | 6.8946241E-05 | -1.4980435E-05 | 3.0783947E-07 |
| 8 | -2.1937661E-03 | 7.7404526E-04 | 6.680541E-05 | -9.7393635E-05 | 1.5605134E-05 | 3.9782319E-06 | -1.4932335E-06 |
| 9 | 5.9334968E-03 | -1.0969611E-02 | 3.4065757E-03 | 1.8417394E-04 | -5.3429973E-04 | 1.4681997E-04 | 1.8372799E-05 |
| 10 | 4.7763524E-02 | -2.3150591E-02 | 7.6205264E-04 | 2.1295787E-03 | -5.390555E-04 | -8.240736E-06 | 2.7168098E-05 |
| 11 | 6.6721811E-03 | -3.2567356E-04 | -2.0397429E-03 | 8.2375539E-05 | 3.7122152E-04 | -1.2787132E-05 | -3.9988878E-05 |
| 12 | 9.5064483E-03 | 1.6736399E-03 | -2.4717124E-03 | -1.4888163E-04 | 3.9152367E-04 | 3.9095434E-06 | -3.7932498E-05 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 1.485818E-09 | 7.5009302E-11 | -1.6294072E-11 | 6.4019669E-13 |
| 4 | 2.5552328E-07 | -4.8714362E-08 | 6.3809377E-09 | -4.1799244E-10 |
| 8 | 8.9648154E-09 | 4.3137744E-08 | -2.7799331E-09 | -2.6070672E-10 |
| 9 | -1.3885925E-05 | 8.5835426E-07 | 3.7965081E-07 | -4.8533285E-08 |
| 10 | -5.5165652E-06 | 5.561757E-08 | 1.5626667E-07 | -1.8023384E-08 |
| 11 | 1.0387041E-06 | 2.3607735E-06 | -3.3655062E-08 | -5.8880437E-08 |
| 12 | 2.9782412E-07 | 2.0754408E-06 | -1.7246222E-08 | -4.9188247E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.13 | mm | 0.0125 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
