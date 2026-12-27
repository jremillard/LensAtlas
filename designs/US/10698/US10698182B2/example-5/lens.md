# Camera lens, 10 elements, 18.539 mm, f/2.07

- lens: US10698182B2/example-5
- source: US10698182B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.539
- f_number: 2.07
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 18.539 mm at f/2.07, with a half field of
41.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.49743 | 1 | 1.71174 / 52.91 | element 1 |
| 2 | 11.49424 | 5.18 | air |  |
| 3 | 26.54448 | 2.456 | 1.5168 / 64.2 | element 2, asphere |
| 4 | 94.2617 | 3.5 | air | asphere |
| 5 | -108.93185 | 1.51 | 1.61708 / 33.87 | element 3 |
| 6 | 13.29261 | 4 | 1.883 / 39.22 | element 4 |
| 7 | -40.04275 | 4.1 | air |  |
| 8 | infinity | 4.435 | air | stop |
| 9 | -22.88672 | 2.085 | 1.73077 / 40.5 | element 5, asphere |
| 10 | -100 | 0.4 | air | asphere |
| 11 | infinity | 4.553 | 1.75449 / 53.31 | element 6 |
| 12 | -11.62822 | 0.62 | 1.60818 / 37.18 | element 7 |
| 13 | 33.88938 | 5 | 1.78654 / 49.35 | element 8 |
| 14 | -15.31297 | 2 | air |  |
| 15 | -199.97329 | 0.54 | 1.77513 / 26.24 | element 9 |
| 16 | 31.48223 | 6.475 | air |  |
| 17 | 90.02046 | 2.1 | 1.618 / 63.33 | element 10 |
| 18 | infinity | 11.003 | air |  |
| 19 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 20 | infinity | 1.001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 5.3606594E-04 | -5.6078921E-04 | 3.3774648E-04 | -1.0276433E-04 | 1.0550517E-05 | 2.5595755E-06 | -7.9875431E-07 |
| 4 | 0 | -7.9030322E-19 | -1.6356097E-04 | 1.6522255E-04 | -6.0963226E-05 | 6.1380484E-06 | 2.1244755E-06 | -5.7362891E-07 |
| 9 | 0 | 2.5097885E-05 | 1.4335917E-04 | -5.7605432E-05 | 3.5275058E-05 | -4.331068E-06 | -2.8340339E-06 | 6.7894204E-07 |
| 10 | 0 | 3.5069803E-04 | 7.1671745E-05 | 1.5195903E-05 | 3.5704519E-05 | -1.0265706E-05 | -2.5834907E-06 | 1.2422874E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 2.4728005E-08 | 1.5511262E-08 | -1.6566863E-09 | -9.5003171E-11 | 2.093582E-11 | -2.3901723E-13 | -8.9681366E-14 |
| 4 | -7.0545237E-09 | 1.5103084E-08 | -8.2829577E-10 | -1.8599761E-10 | 1.6747148E-11 | 1.0712189E-12 | -1.2737397E-13 |
| 9 | 1.1128504E-07 | -4.7933642E-08 | -8.50599E-10 | 1.8931647E-09 | -9.5353809E-11 | -4.0205855E-11 | 2.4208992E-12 |
| 10 | 5.5504231E-08 | -7.617356E-08 | 2.8367934E-09 | 2.6403771E-09 | -2.094528E-10 | -5.3015453E-11 | 5.5905349E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 3.1883731E-15 | 4.3179666E-17 | 0 | 0 |
| 4 | -2.1977196E-15 | 3.4252315E-16 | 0 | 0 |
| 9 | 4.8740687E-13 | 4.880304E-14 | -2.1080645E-14 | 1.2929467E-15 |
| 10 | 5.6230981E-13 | -6.8796588E-14 | -2.5677751E-15 | 3.412553E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.539 | mm | 0.0742 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.88 | mm | 0.0555 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 15.1816). The patent means something else, or the number was misread.
