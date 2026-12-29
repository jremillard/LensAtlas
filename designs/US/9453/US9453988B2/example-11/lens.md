# Camera lens, 6 elements, 4.74 mm

- lens: US9453988B2/example-11
- source: US9453988B2
- example: Example 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.74
- f_number: 1.6
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 4.74 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.0391 | 0.9 | 1.755 / 52.3 | element 1 |
| 2 | 3.6694 | 3.64233 | air |  |
| 3 | 8.1091 | 2.5 | 1.8208 / 42.7 | element 2 |
| 4 | -8.742 | 0.25 | air |  |
| 5 | infinity | 0.99982 | air | stop |
| 6 | -5.0354 | 0.8 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 15.3194 | 0.48 | air | asphere |
| 8 | 10.8015 | 2.2 | 1.53114 / 55.4 | element 4, asphere |
| 9 | -4.2249 | 0.22 | air | asphere |
| 10 | 16.3997 | 2.50006 | 1.53114 / 55.4 | element 5, asphere |
| 11 | -4.8924 | 0.6 | air |  |
| 12 | -4.5756 | 0.8 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 0.1 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 3.07284 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -2.7025319E-04 | 4.5732506E-05 | 1.0233093E-05 | -5.5613762E-07 | -9.3846047E-07 | -2.6518652E-07 | 2.8230855E-08 |
| 7 | -1 | -2.2400561E-04 | 2.1549486E-03 | -3.3231863E-03 | 3.4611213E-03 | -1.366555E-03 | 9.7590836E-05 | 7.7273291E-05 |
| 8 | 0 | 1.7287109E-04 | 2.9809328E-05 | 6.1412992E-06 | 1.7054721E-06 | 6.0205957E-07 | 2.2812878E-07 | 8.3937261E-08 |
| 9 | 0 | 0 | 1.6242595E-03 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1 | -4.6940721E-04 | 1.9593801E-04 | -2.1283444E-03 | 9.4854193E-04 | -2.4922676E-04 | 1.8086987E-05 | 0 |
| 12 | -1 | -1.0583237E-02 | 1.4889178E-02 | -9.111591E-03 | 3.2282397E-03 | -5.9394923E-04 | 4.1756415E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | 8.223413E-08 |
| 7 | -1.4400348E-05 |
| 8 | 2.6945473E-08 |
| 9 | 0 |
| 10 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.74 | mm | 0.019 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
