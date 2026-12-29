# Camera lens, 5 elements, 4.63 mm

- lens: US9753248B2/example-5
- source: US9753248B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: 1.9
- half_field_deg: 27.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 4 aspheric surfaces. The focal length is 4.63 mm.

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
- Half field: 27.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.6304 | 1.15 | 1.755 / 52.3 | element 1 |
| 2 | 3.063 | 2.3097 | air |  |
| 3 | 7.471 | 3.7511 | 1.83481 / 42.7 | element 2 |
| 4 | -6.423 | -0.1 | air |  |
| 5 | infinity | 1.9999 | air | stop |
| 6 | -2.4341 | 0.74 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 6.2965 | 0.15 | air | asphere |
| 8 | 4.1942 | 1.756 | 1.53156 / 55.1 | element 4, asphere |
| 9 | -6.3387 | 0.2285 | air | conic |
| 10 | 3.5998 | 1.7801 | 1.53156 / 55.1 | element 5, asphere |
| 11 | infinity | 3 | air |  |
| 12 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 13 | infinity | 1.6116 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | -5.6104985E-03 | 1.1559937E-02 | 7.3011842E-04 | -1.0560347E-03 | -2.7673189E-04 | 1.0313097E-04 | 5.7837474E-05 |
| 7 | -1 | -1.6790467E-02 | -7.7088238E-04 | 2.2151459E-03 | -2.0487645E-04 | 2.4026798E-05 | -1.5786419E-04 | 7.7273291E-05 |
| 8 | -4.1504 | -1.1643761E-02 | 4.8746791E-03 | -4.0422405E-04 | -2.067183E-04 | -8.9857736E-05 | 2.0958762E-05 | 5.0895465E-05 |
| 9 | 0.1977018 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1 | -1.1237502E-03 | -7.8006806E-03 | 1.0641584E-03 | 3.1765316E-04 | -1.0885807E-04 | 9.4126869E-06 | 0 |

| surface | A10 |
|---|---|
| 6 | -3.3475651E-05 |
| 7 | -1.4400348E-05 |
| 8 | -1.6871316E-05 |
| 9 | 0 |
| 10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
