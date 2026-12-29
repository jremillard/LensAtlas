# Camera lens, 5 elements, 5.11 mm

- lens: US8670192B2/example-9
- source: US8670192B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.11
- f_number: 1.8
- half_field_deg: 26.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 5.11 mm.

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
- Half field: 26.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.4301 | 1.196 | 1.48749 / 70.2 | element 1 |
| 2 | 3.4141 | 2.0362 | air |  |
| 3 | 5.8387 | 3.4859 | 1.755 / 52.3 | element 2 |
| 4 | -7.655 | -0.0038 | air |  |
| 5 | infinity | 1.7993 | air | stop |
| 6 | -3.9967 | 0.7 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 5.6042 | 0.15 | air | asphere |
| 8 | 4.9902 | 1.8691 | 1.53389 / 56 | element 4, asphere |
| 9 | -6.0554 | 0.2 | air | asphere |
| 10 | 5.0862 | 1.4002 | 1.53389 / 56 | element 5, asphere |
| 11 | 74.9993 | 4 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 1.6104 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 2.1869563E-04 | -6.5536129E-04 | -6.6240892E-04 | -1.6041917E-04 | 2.464778E-05 | 3.5090119E-05 | -3.1859105E-05 |
| 7 | -1 | 6.9153266E-04 | -1.0025523E-03 | 6.0242397E-05 | 1.5294276E-04 | -7.9734979E-05 | -1.8833267E-04 | 7.7273291E-05 |
| 8 | -4.1504 | 4.2516609E-04 | 3.7182543E-03 | 1.5985155E-05 | -4.8259166E-05 | -1.0026883E-05 | 7.7639222E-06 | -1.507341E-05 |
| 9 | -6.247 | -2.9256157E-03 | -1.2205174E-03 | -1.0665609E-04 | 2.2736747E-04 | -1.3698269E-05 | 6.436797E-05 | 0 |
| 10 | -1 | -2.207132E-03 | 3.3674072E-04 | 4.3155583E-05 | -9.7597209E-06 | -1.2584054E-05 | 4.5692829E-06 | 0 |
| 11 | -1 | 1.1788886E-03 | 4.9143804E-05 | 1.0595181E-04 | -2.6838948E-05 | -2.4672577E-05 | 5.3531323E-06 | 0 |

| surface | A10 |
|---|---|
| 6 | -1.9862309E-06 |
| 7 | -1.4400348E-05 |
| 8 | 3.8485476E-06 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.11 | mm | 0.0204 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
