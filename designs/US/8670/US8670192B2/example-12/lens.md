# Camera lens, 5 elements, 4.48 mm

- lens: US8670192B2/example-12
- source: US8670192B2
- example: Example 12, TABLE-US-00012 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.48
- f_number: 1.8
- half_field_deg: 28.6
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
- Half field: 28.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.6485 | 1.196 | 1.58913 / 61.1 | element 1 |
| 2 | 3.3471 | 1.5362 | air |  |
| 3 | 6.3853 | 3.4856 | 1.804 / 46.6 | element 2 |
| 4 | -6.7446 | 0.3108 | air |  |
| 5 | infinity | 1.9482 | air | stop |
| 6 | -3.0432 | 0.7 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 6.6761 | 0.15 | air | asphere |
| 8 | 4.4417 | 1.6444 | 1.53389 / 56 | element 4, asphere |
| 9 | -5.2058 | 0.2 | air | asphere |
| 10 | 5.7589 | 1.6 | 1.53389 / 56 | element 5, asphere |
| 11 | -14.5488 | 4 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.4004 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 2.9095201E-03 | -9.1895569E-04 | -2.6296197E-04 | 9.4757872E-05 | 9.9686846E-05 | 3.4513061E-05 | -4.2988324E-05 |
| 7 | -1 | -1.638106E-03 | -1.4354548E-03 | -2.329662E-04 | 1.112855E-04 | 4.360188E-05 | -2.1925819E-04 | 7.7273291E-05 |
| 8 | -4.1504 | -4.7519149E-04 | 3.463607E-03 | 5.7369523E-05 | -3.567035E-05 | -1.7374296E-05 | -2.0736428E-06 | -1.4571187E-05 |
| 9 | -6.247 | -4.7975994E-03 | -1.7887832E-04 | 5.3864406E-05 | 2.9872505E-04 | 7.0633891E-05 | 3.942206E-05 | 0 |
| 10 | -1 | -3.3864288E-03 | -4.4627145E-04 | -2.5219404E-05 | 8.4826557E-06 | 3.717596E-05 | 4.2070433E-05 | 0 |
| 11 | -1 | 2.0681477E-03 | 3.658347E-04 | -6.6145354E-05 | -8.1137367E-05 | 1.5699505E-05 | 6.884438E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -1.4726255E-05 |
| 7 | -1.4400348E-05 |
| 8 | 6.5644194E-06 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.48 | mm | 0.0179 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
