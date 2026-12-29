# Miniature camera lens, 6 elements, 4.041 mm, f/2.05

- lens: US9488799B2/example-1
- source: US9488799B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.041
- f_number: 2.05
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 6 elements and 12 aspheric surfaces. The focal length is 4.041 mm at
f/2.05, with a half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.125 | air | stop |
| 2 | 1.88325 | 0.574 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -20.10153 | 0.081 | air | asphere |
| 4 | 4.61352 | 0.261 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 1.81648 | 0.293 | air | asphere |
| 6 | 6.00253 | 0.509 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -21.9006 | 0.361 | air | asphere |
| 8 | -4.07894 | 0.351 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.26791 | 0.061 | air | asphere |
| 10 | -1.08369 | 0.272 | 1.6335 / 23.62 | element 5, asphere |
| 11 | -1.22296 | 0.397 | air | asphere |
| 12 | -25.31657 | 0.463 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 1.46627 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.559 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.4315328 | -3.9829163E-02 | 1.2638668E-01 | -5.9067618E-01 | 1.7711601E+00 | -3.2412623E+00 | 3.1593905E+00 | -1.706467E-01 |
| 3 | 86.746683 | 8.4323714E-01 | -1.6509946E+01 | 1.2248872E+02 | -4.8987404E+02 | 1.1219125E+03 | -1.3438062E+03 | 3.4871903E+02 |
| 4 | -22.412933 | -2.4937579E-01 | 3.3484589E-02 | 8.2089237E-01 | -9.6886387E-01 | 1.4187058E+00 | -2.5055281E+00 | 7.9481198E-01 |
| 5 | -8.1864071 | -1.0720313E-01 | 1.378506E-01 | 1.8874254E-01 | -1.1751827E-01 | -1.6824347E-01 | -3.4857466E-02 | 8.1265694E-02 |
| 6 | 11.521251 | -2.3581711E-01 | 6.8514143E-01 | -1.8325743E+00 | 2.6661773E+00 | -2.0039046E+00 | 1.6095467E+00 | -2.3260381E+00 |
| 7 | -8.1859143 | -2.3153051E-01 | 6.206149E-01 | -3.812211E-01 | -4.1474333E+00 | 1.1810092E+01 | -1.334172E+01 | 7.7428966E+00 |
| 8 | -398.34835 | -8.5238682E-01 | -7.0235412E-01 | 1.972883E+01 | -8.1879483E+01 | 1.7096699E+02 | -1.7257458E+02 | -2.614983E+01 |
| 9 | -0.19623475 | -4.6200743E-01 | 3.0825281E+00 | -5.3690644E+00 | 3.7508008E+00 | -2.2397884E+00 | 1.2185132E+00 | 7.7256039E+00 |
| 10 | -3.9558256 | -2.1434784E-01 | 1.7569563E+00 | -2.3518987E+00 | 5.01647E-01 | -1.4247877E+00 | 2.7617469E+00 | 2.7369257E+00 |
| 11 | -1.016774418 | 2.6836145E-01 | 2.9411492E-01 | -5.3494194E-01 | -2.1191873E-01 | 4.1108092E-02 | 9.4557297E-01 | -1.1236986E+00 |
| 12 | 8.9406339 | -1.4474542E-01 | 2.5917588E-02 | -1.751482E-03 | 9.8292207E-03 | 5.0011676E-03 | -1.6648813E-03 | -1.2826884E-04 |
| 13 | -6.64611 | -2.0851127E-01 | 1.9463151E-01 | -8.4590629E-02 | 1.0854537E-02 | 5.0576899E-03 | -1.4667057E-03 | -5.5027531E-04 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -5.0124329E+00 | 9.0392629E+00 | -7.9684589E+00 | 3.22904E+00 | -2.0144757E-01 | -1.4918322E-01 |
| 3 | 9.9973053E+02 | -6.7979974E+02 | -1.0675739E+03 | 1.8343142E+03 | -1.0512754E+03 | 2.2078842E+02 |
| 4 | 4.1543888E-01 | 2.5422679E+00 | -2.4754147E+00 | -1.5545428E+00 | 2.2189748E+00 | -5.4400392E-01 |
| 5 | 1.0468305E-01 | 8.2317886E-02 | -2.1249246E-01 | 5.1000215E-03 | 8.9737208E-02 | -2.8802425E-02 |
| 6 | -3.765231E+00 | 1.7823958E+01 | -2.2302686E+01 | 1.14772E+01 | -1.6225406E+00 | -3.0046753E-01 |
| 7 | -7.8280758E+00 | 1.3340039E+01 | -1.2025306E+01 | 5.3979324E+00 | -1.3161051E+00 | 1.8575846E-01 |
| 8 | 3.1935976E+02 | -4.3157651E+02 | 2.8277191E+02 | -8.3626005E+01 | 6.0092929E-01 | 3.7221551E+00 |
| 9 | -1.6902509E+01 | 1.1534816E+01 | 3.6633095E-01 | -4.2101042E+00 | 1.9026323E+00 | -2.5413382E-01 |
| 10 | -7.2571548E+00 | 3.2302403E+00 | 1.6810086E+00 | -1.8750999E+00 | 5.40627E-01 | -4.4973812E-02 |
| 11 | 7.6208517E-01 | -4.7204658E-01 | 2.2852131E-01 | -6.163807E-02 | 6.3795155E-03 | 8.7381827E-05 |
| 12 | -8.2852675E-05 | -6.7853784E-05 | -5.7307955E-05 | -1.8489791E-05 | 3.8833324E-05 | -7.8563619E-06 |
| 13 | 2.4256689E-04 | 5.9675855E-05 | -7.9412367E-05 | 3.1471544E-05 | -6.1211152E-06 | 4.8476518E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.041 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.097 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
- Surface 1: the program had read the number of the example and the focal length as its radius and
  thickness. The patent prints a plane stop with the distance -0.125.
