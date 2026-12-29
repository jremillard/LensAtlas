# Camera lens, 5 elements, 4.63 mm

- lens: US9753248B2/example-4
- source: US9753248B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: 1.9
- half_field_deg: 27.1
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
- Half field: 27.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.5361 | 0.8 | 1.58913 / 61.1 | element 1 |
| 2 | 3.0126 | 2.3572 | air |  |
| 3 | 9.1283 | 4.0808 | 1.83481 / 42.7 | element 2 |
| 4 | -6.1636 | -0.1 | air |  |
| 5 | infinity | 1.9999 | air | stop |
| 6 | -2.6514 | 0.75 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 5.1283 | 0.1784 | air | asphere |
| 8 | 5.3979 | 1.7838 | 1.53156 / 55.1 | element 4, asphere |
| 9 | -4.6349 | 0.2318 | air | conic |
| 10 | 3.7251 | 1.7801 | 1.53156 / 55.1 | element 5, asphere |
| 11 | infinity | 4 | air |  |
| 12 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.2337 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | -6.5022436E-03 | 6.3818055E-03 | 6.6318434E-05 | -9.751011E-04 | -1.7932219E-04 | 1.5515118E-04 | 9.0128328E-05 |
| 7 | -1 | -1.8445212E-02 | -1.2994037E-03 | 1.4739498E-03 | -3.1479998E-04 | 2.3480128E-04 | -8.593792E-05 | 7.7273291E-05 |
| 8 | -4.1504 | -1.1453761E-02 | 4.6859253E-03 | -2.9894152E-04 | -1.8202339E-04 | -9.1866666E-05 | 1.3354356E-05 | 5.2791328E-05 |
| 9 | -0.09133631 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1 | -8.625097E-04 | -6.2051465E-03 | 1.3831654E-03 | 2.4954122E-04 | -1.8479728E-04 | 2.3390572E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -9.6231362E-06 |
| 7 | -1.4400348E-05 |
| 8 | -1.0806298E-05 |
| 9 | 0 |
| 10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
