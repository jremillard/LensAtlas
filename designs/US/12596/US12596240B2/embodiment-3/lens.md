# Camera lens, 7 elements, 11.598 mm, f/3.4

- lens: US12596240B2/embodiment-3
- source: US12596240B2
- example: Embodiment 3, TABLE-US-00011 in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.598
- f_number: 3.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by BEIJING XIAOMI MOBILE SOFTWARE CO., LTD. from the patent "Optical system and
photographing device having optical system". It has 7 elements and 14 aspheric surfaces. The focal
length is 11.598 mm at f/3.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5 | 0.706 | 1.5731 / 37.65 | element 1, asphere |
| 2 | -10.173 | 0.993 | air | asphere |
| 3 | -8.056 | 0.3 | 1.6714 / 19.27 | element 2, asphere |
| 4 | 6.129 | 0.3 | air | asphere |
| 5 | 4.306 | 0.86 | 1.5445 / 55.96 | element 3, asphere |
| 6 | -2.901 | 0.5 | air | stop, asphere |
| 7 | -4.269 | 0.388 | 1.5445 / 55.96 | element 4, asphere |
| 8 | 2.842 | 1.255 | air | asphere |
| 9 | 33.107 | 0.481 | 1.6714 / 19.27 | element 5, asphere |
| 10 | -20.856 | 2.787 | air | asphere |
| 11 | -8.636 | 0.6 | 1.6714 / 19.27 | element 6, asphere |
| 12 | -5.869 | 0.397 | air | asphere |
| 13 | -2.388 | 0.432 | 1.5445 / 55.96 | element 7, asphere |
| 14 | -3.516 | 0.5 | air | asphere |
| 15 | infinity | 0.105 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.195 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.9112E-03 | -1.5546E-05 | 6.7772E-04 | -6.139E-05 |
| 2 | 0 | 1.8475E-03 | 7.8046E-04 | 7.4538E-04 | -1.435E-04 |
| 3 | 0 | -2.4046E-03 | -1.4414E-03 | -5.4986E-04 | -4.4954E-04 |
| 4 | 0 | -3.2006E-03 | -3.1773E-03 | -7.586E-04 | 1.7843E-04 |
| 5 | 0 | -1.2499E-02 | -2.9279E-03 | -8.2432E-04 | 5.1155E-04 |
| 6 | 0 | -2.6964E-04 | -7.1603E-04 | -1.2165E-03 | 3.9514E-04 |
| 7 | 0 | 1.4553E-01 | -1.0374E-01 | 5.0677E-02 | -1.1549E-02 |
| 8 | 0 | 1.6999E-01 | -7.8555E-02 | 3.6428E-02 | -3.2533E-03 |
| 9 | 0 | -3.231E-02 | 7.0395E-03 | -3.1606E-03 | 9.0266E-04 |
| 10 | 0 | -4.4445E-02 | 4.4951E-03 | -2.439E-03 | 1.8147E-04 |
| 11 | 0 | -2.7469E-02 | -6.6085E-03 | 2.3747E-04 | 3.3901E-04 |
| 12 | 0 | -2.1601E-02 | -6.6923E-04 | 5.7099E-04 | -1.0567E-05 |
| 13 | 0 | 3.557E-02 | 6.543E-03 | -7.4509E-04 | -6.9896E-05 |
| 14 | 0 | 2.5797E-02 | -3.5508E-03 | 2.0065E-03 | -3.3999E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.598 | mm | 0.0464 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Image height 2.06 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
