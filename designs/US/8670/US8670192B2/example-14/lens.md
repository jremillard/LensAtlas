# Camera lens, 5 elements, 5.1 mm

- lens: US8670192B2/example-14
- source: US8670192B2
- example: Example 14, TABLE-US-00014 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.1
- f_number: 2
- half_field_deg: 28.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 5.1 mm.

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
- Half field: 28.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.7499 | 1.196 | 1.62041 / 60.3 | element 1 |
| 2 | 3.5117 | 1.1482 | air |  |
| 3 | 5.8779 | 3.4859 | 1.788 / 47.4 | element 2 |
| 4 | -6.926 | 0.5203 | air |  |
| 5 | infinity | 1.7679 | air | stop |
| 6 | -8.3685 | 0.7 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 4.3815 | 0.15 | air | asphere |
| 8 | 5.1185 | 1.8 | 1.53389 / 56 | element 4, asphere |
| 9 | -7.4307 | 0.2 | air | asphere |
| 10 | 5.6183 | 1.4002 | 1.53389 / 56 | element 5, asphere |
| 11 | -89.1466 | 4 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 2.892 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 1.9647839E-03 | -7.8432787E-04 | -6.6235359E-04 | -1.6300405E-04 | -1.9360412E-06 | 2.1726026E-05 | -4.1718846E-05 |
| 7 | -1 | 1.2253061E-03 | -6.9892884E-04 | 1.1859474E-04 | 1.2369374E-04 | -1.6529863E-04 | -2.125975E-04 | 7.7273291E-05 |
| 8 | -4.1504 | -7.0640648E-04 | 3.4462725E-03 | -6.7297913E-06 | -3.9840963E-05 | -5.9385381E-06 | 9.7202452E-06 | -2.1000509E-05 |
| 9 | -6.247 | -1.5746642E-03 | -7.6628348E-04 | -7.2953797E-05 | 2.007154E-04 | -1.2016458E-04 | 4.3753765E-05 | 0 |
| 10 | -1 | -1.3476359E-03 | 1.1801481E-04 | 8.0031161E-05 | -1.7330647E-05 | -8.1174407E-05 | -4.7738318E-05 | 0 |
| 11 | -1 | -1.4118633E-03 | -3.4514338E-04 | -8.7575651E-05 | -9.5907359E-05 | -9.6026604E-05 | -1.4952729E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -9.7049178E-06 |
| 7 | -1.4400348E-05 |
| 8 | -2.535843E-06 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.1 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
