# Camera lens, 5 elements, 4.48 mm

- lens: US8670192B2/example-16
- source: US8670192B2
- example: Example 16, TABLE-US-00016 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.48
- f_number: 2
- half_field_deg: 30.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 4.48 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.7518 | 1.196 | 1.58913 / 61.1 | element 1 |
| 2 | 4.0976 | 1.9412 | air |  |
| 3 | 5.6648 | 3.4861 | 1.883 / 40.8 | element 2 |
| 4 | -8.5981 | 0.1541 | air |  |
| 5 | infinity | 0.7942 | air | stop |
| 6 | -3.2163 | 0.7 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 4.9408 | 0.15 | air | asphere |
| 8 | 4.2239 | 2.0147 | 1.53389 / 56 | element 4, asphere |
| 9 | -5.3496 | 0.2 | air | asphere |
| 10 | 4.6585 | 1.4002 | 1.53389 / 56 | element 5, asphere |
| 11 | 74.9995 | 4 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.9343 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 3.2487664E-04 | -3.0433278E-04 | -2.5044545E-04 | 2.8380751E-05 | 7.3176261E-05 | 4.1173565E-05 | -3.2526995E-05 |
| 7 | -1 | -1.3898717E-03 | -1.4974243E-03 | -1.1883616E-04 | 1.2403156E-04 | -2.9658062E-05 | -1.6553625E-04 | 7.7273291E-05 |
| 8 | -4.1504 | 8.2421994E-04 | 3.6466508E-03 | 9.4341211E-06 | -5.4218695E-05 | -1.4943625E-05 | 5.3259581E-06 | -1.2250389E-05 |
| 9 | -6.247 | -3.496385E-03 | -4.2876187E-04 | 6.0405406E-05 | 2.6649827E-04 | 1.4128441E-05 | 7.0641803E-05 | 0 |
| 10 | -1 | -4.4122977E-04 | 1.5120126E-04 | 1.8071005E-05 | -3.000574E-05 | 1.1206384E-05 | 5.0153717E-05 | 0 |
| 11 | -1 | 3.6350878E-03 | 4.7198832E-05 | -3.5361784E-04 | -1.920791E-04 | 2.0212315E-05 | 9.1380311E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -6.8112242E-06 |
| 7 | -1.4400348E-05 |
| 8 | 6.9794471E-06 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.48 | mm | 0.0179 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
