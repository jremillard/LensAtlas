# Camera lens, 10 elements, 14.47 mm, f/2.88

- lens: US9465202B2/example-1
- source: US9465202B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.47
- f_number: 2.88
- half_field_deg: 44.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus". It
has 10 elements and 4 aspheric surfaces. The focal length is 14.47 mm at f/2.88, with a half field
of 44.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.47 | 1.28 | 1.57135 / 53 | element 1 |
| 2 | 13.366 | 5.87 | air |  |
| 3 | 34.115 | 2.5 | 1.58312 / 59.4 | element 2, asphere |
| 4 | 8.652 | 4.36 | air | asphere |
| 5 | 19.242 | 9.35 | 1.88299 / 40.8 | element 3 |
| 6 | -15.365 | 1.04 | 1.5927 / 35.3 | element 4 |
| 7 | 65.976 | 3.5 | air |  |
| 8 | infinity | 4 | air | stop |
| 9 | -135.66 | 0.81 | 1.54072 / 47.2 | element 5 |
| 10 | 10.267 | 3.56 | 1.497 / 81.5 | element 6 |
| 11 | 310.98 | 0.15 | air |  |
| 12 | 16.67 | 4.58 | 1.59522 / 67.7 | element 7 |
| 13 | -38.648 | 3.48 | air |  |
| 14 | -31.646 | 3.99 | 1.58312 / 59.4 | element 8, asphere |
| 15 | -14.923 | 0.15 | air | asphere |
| 16 | -24.453 | 1.05 | 1.673 / 38.1 | element 9 |
| 17 | 21.331 | 8.08 | 1.497 / 81.5 | element 10 |
| 18 | -21.331 | 11.46 | air |  |
| 19 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 20 | infinity | -0.000536 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.0465349E-03 | -1.4397107E-03 | 1.0398983E-03 | -3.1920537E-04 | 9.8764948E-06 | 2.0049033E-05 | -4.523444E-06 |
| 4 | -1 | -2.0064589E-04 | 8.7627361E-04 | -4.6280566E-04 | 5.4357538E-05 | 5.3965805E-05 | -1.8881007E-05 | -1.2980213E-06 |
| 14 | -1 | 6.6209788E-04 | -3.0527109E-04 | -3.7260454E-04 | 5.0663981E-04 | -2.4264898E-04 | 3.8450732E-05 | 9.5922739E-06 |
| 15 | -1 | 1.8582591E-03 | -2.258189E-03 | 1.3297504E-03 | -2.6424215E-04 | -5.0654566E-05 | 2.8177517E-05 | -8.5212341E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.2044515E-07 | 1.6644987E-07 | -1.5441504E-08 | -2.0089199E-09 | 4.2314856E-10 | -4.4798993E-12 | -4.0229593E-12 |
| 4 | 1.4300798E-06 | -9.878293E-08 | -4.7407088E-08 | 6.8759162E-09 | 6.8689587E-10 | -1.7107481E-10 | -1.262354E-12 |
| 14 | -4.7789385E-06 | 4.4093736E-07 | 1.0955244E-07 | -2.6889472E-08 | 5.1554995E-10 | 4.1805549E-10 | -4.3160704E-11 |
| 15 | -1.1794696E-06 | 1.0703228E-07 | 3.2734368E-08 | -4.4313123E-09 | -5.5463438E-10 | 1.0524468E-10 | 4.0137487E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 2.6771169E-13 | 8.864113E-15 | -1.468078E-15 | 4.1786408E-17 |
| 4 | 1.9335761E-12 | -6.5410638E-14 | -8.3761467E-15 | 4.7807633E-16 |
| 14 | -6.5726519E-13 | 3.3491667E-13 | -1.8401488E-14 | 2.8240933E-16 |
| 15 | -1.3923536E-12 | 2.3442922E-14 | 7.1987544E-15 | -3.4821496E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.47 | mm | 0.0579 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.3 | mm | 0.0532 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.5 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
