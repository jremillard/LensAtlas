# Camera lens, 5 elements, 5.58 mm

- lens: US8670192B2/example-5
- source: US8670192B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.58
- f_number: 1.8
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 5.58 mm.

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
- Half field: 23.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.4755 | 1.196 | 1.58913 / 61.1 | element 1 |
| 2 | 3.4671 | 1.7297 | air |  |
| 3 | 5.9015 | 3.486 | 1.788 / 47.4 | element 2 |
| 4 | -7.7213 | 0.1108 | air |  |
| 5 | infinity | 1.7633 | air | stop |
| 6 | -4.0673 | 0.7 | 1.63355 / 23.6 | element 3, asphere |
| 7 | 5.6271 | 0.15 | air | asphere |
| 8 | 4.5276 | 2.433 | 1.51104 / 56.8 | element 4, asphere |
| 9 | -5.9265 | 0.2 | air | asphere |
| 10 | 5.2795 | 1.4002 | 1.51104 / 56.8 | element 5, asphere |
| 11 | 85.0009 | 4 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 2.1403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 1.445316E-03 | -5.0521608E-04 | -5.2169114E-04 | -1.1096814E-04 | 1.2875847E-05 | 1.7807387E-05 | -4.4373849E-05 |
| 7 | -1 | 4.9510916E-04 | -9.1258248E-04 | 1.1111402E-04 | 1.6056681E-04 | -1.1977188E-04 | -2.2560934E-04 | 7.7273291E-05 |
| 8 | -4.1504 | 5.4063636E-04 | 3.7544397E-03 | 3.1597391E-05 | -4.9754543E-05 | -1.670343E-05 | 1.2669522E-06 | -1.9229329E-05 |
| 9 | -6.247 | -2.866544E-03 | -1.508978E-03 | -1.6419681E-04 | 2.2237079E-04 | -7.9565089E-06 | 5.6816421E-05 | 0 |
| 10 | -1 | -2.5309264E-03 | 3.281071E-04 | 5.6581513E-05 | -2.2558428E-05 | -1.7116414E-05 | 3.759258E-06 | 0 |
| 11 | -1 | 1.4593309E-03 | 1.1815652E-04 | 1.2299779E-04 | -1.4591394E-05 | -4.112406E-05 | 1.7157576E-06 | 0 |

| surface | A10 |
|---|---|
| 6 | -1.0141562E-05 |
| 7 | -1.4400348E-05 |
| 8 | 3.9583927E-06 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.58 | mm | 0.0223 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
