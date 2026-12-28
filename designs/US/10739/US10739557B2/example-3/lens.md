# Camera lens, 10 elements, 16.508 mm, f/2.06

- lens: US10739557B2/example-3
- source: US10739557B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.508
- f_number: 2.06
- half_field_deg: 40.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 3 aspheric surfaces. The focal length is 16.508 mm at f/2.06, with a half field of
40.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.01378 | 1.999 | 1.804 / 46.58 | element 1 |
| 2 | 19.63889 | 6.517 | air |  |
| 3 | 36.66391 | 3.914 | 1.90366 / 31.34 | element 2 |
| 4 | 164.79785 | 4.452 | air |  |
| 5 | 41.71019 | 1.199 | 1.497 / 81.61 | element 3 |
| 6 | 10.0754 | 12.149 | air |  |
| 7 | 20.05162 | 4.439 | 1.741 / 52.64 | element 4 |
| 8 | -15.65457 | 1.176 | 1.84666 / 23.78 | element 5 |
| 9 | -24.08319 | 1.504 | air |  |
| 10 | infinity | 3.084 | air | stop |
| 11 | -13.30426 | 0.897 | 1.6727 / 32.1 | element 6 |
| 12 | 20.50802 | 4.031 | 1.80139 / 45.45 | element 7 |
| 13 | -13.02611 | 2.79 | air | asphere |
| 14 | -7.97787 | 1.546 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -10.93142 | 5.594 | air | asphere |
| 16 | -14.63041 | 1.451 | 1.94595 / 17.98 | element 9 |
| 17 | -19.20114 | 0.149 | air |  |
| 18 | 88 | 2.92 | 1.91082 / 35.25 | element 10 |
| 19 | -88 | 5 | air |  |
| 20 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 21 | infinity | 2.632 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 13 | -1 | -3.4905723E-04 | 4.8059813E-04 | -2.9872044E-04 | 1.0761867E-04 | -5.9274075E-06 | -9.3636659E-06 | 2.5929584E-06 |
| 14 | -1 | -9.9904822E-06 | 8.6604579E-04 | 8.4755805E-05 | -1.0025971E-04 | 3.9653127E-05 | -4.205285E-06 | -1.6042886E-06 |
| 15 | -1 | 7.2942655E-04 | -1.6081357E-04 | 5.3756316E-04 | -1.5086178E-04 | -4.8018892E-06 | 1.3264134E-05 | -2.1579041E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 13 | 1.5846999E-07 | -1.5273453E-07 | 1.0113606E-08 | 3.6770685E-09 | -3.9153331E-10 | -6.8912172E-11 | 1.013098E-11 |
| 14 | 5.1165866E-07 | -1.6995265E-08 | -1.3538768E-08 | 1.8635636E-09 | 1.042806E-10 | -3.7906349E-11 | 1.0555601E-12 |
| 15 | -3.155945E-07 | 1.1338241E-07 | -1.2587904E-09 | -2.3580736E-09 | 1.4144475E-10 | 2.6975308E-11 | -2.5065441E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 13 | 4.2949688E-13 | -9.0990962E-14 | -1.8025717E-15 | 3.9493243E-16 |
| 14 | 3.1552119E-13 | -2.0138868E-14 | -9.7986284E-16 | 8.5861779E-17 |
| 15 | -1.3929119E-13 | 1.6952879E-14 | 3.0860955E-16 | -4.5333491E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.508 | mm | 0.066 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 9.478 | mm | 0.0379 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
