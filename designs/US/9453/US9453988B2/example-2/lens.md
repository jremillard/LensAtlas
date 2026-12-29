# Camera lens, 6 elements, 4.56 mm

- lens: US9453988B2/example-2
- source: US9453988B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.56
- f_number: 1.6
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 4.56 mm.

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
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.0069 | 0.80007 | 1.58913 / 61.1 | element 1 |
| 2 | 2.7182 | 2.0573 | air |  |
| 3 | 10.3335 | 4.26649 | 1.804 / 46.6 | element 2 |
| 4 | -5.1359 | -0.1 | air |  |
| 5 | infinity | 1.50674 | air | stop |
| 6 | -7.233 | 0.75 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 3.8299 | 0.4 | air | asphere |
| 8 | 4.9035 | 2.5 | 1.53114 / 55.4 | element 4, asphere |
| 9 | -10.3465 | 0.22 | air | asphere |
| 10 | 3.4476 | 1.80006 | 1.53114 / 55.4 | element 5, asphere |
| 11 | -535.131 | 0.7 | air | asphere |
| 12 | -16.6369 | 0.90008 | 1.84666 / 23.8 | element 6 |
| 13 | infinity | 0.05 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.61461 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 4.5799028E-03 | -3.7035867E-02 | 2.4720952E-03 | 1.7250243E-02 | -9.0086453E-03 | 1.3915523E-03 | 0 |
| 7 | -1 | -6.6492821E-04 | -4.2272515E-02 | 1.0027804E-02 | 9.1877043E-03 | -5.2056582E-03 | 6.7816127E-04 | 7.7273291E-05 |
| 8 | 0 | 0 | -3.5213113E-03 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | -3.4699256E-03 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1 | 6.8626524E-03 | -1.0977517E-02 | 3.7818998E-03 | -7.8649204E-06 | -3.3680932E-04 | 5.603509E-05 | 0 |
| 11 | 0 | 2.3653613E-02 | -2.4183039E-02 | 1.862747E-02 | -5.626632E-03 | 4.5458382E-04 | 4.3434307E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | 0 |
| 7 | -1.4400348E-05 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.56 | mm | 0.0182 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
