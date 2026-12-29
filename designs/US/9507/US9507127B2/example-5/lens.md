# Camera lens, 7 elements, 4.89 mm

- lens: US9507127B2/example-5
- source: US9507127B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.89
- f_number: 1.5
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 3 aspheric surfaces. The focal length is 4.89 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.8808 | 0.7999 | 1.7725 / 49.6 | element 1 |
| 2 | 3.9724 | 2.1179 | air |  |
| 3 | -133.6526 | 2.7 | 1.9229 / 20.9 | element 2, asphere |
| 4 | -10.1653 | 0.2497 | air |  |
| 5 | 33.3742 | 3.55 | 1.618 / 63.3 | element 3 |
| 6 | -6.8191 | 0.2 | air |  |
| 7 | infinity | 0.7499 | air | stop |
| 8 | -9.0334 | 0.9781 | 1.9229 / 18.9 | element 4 |
| 9 | 12.9643 | 0.6 | air |  |
| 10 | -132.8394 | 3 | 1.8061 / 40.9 | element 5, asphere |
| 11 | -6.8855 | 0.1072 | air | asphere |
| 12 | 7.7158 | 3.6 | 1.618 / 63.3 | element 6 |
| 13 | -7.7157 | 0.8801 | air |  |
| 14 | -5.5336 | 0.8999 | 1.6364 / 34.5 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.64988 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.1804103E-03 | 2.2329945E-03 | -1.9711382E-03 | 4.4551577E-04 | -1.9615356E-05 | 5.5820916E-05 | -3.1854677E-05 |
| 10 | 0 | 8.5939603E-03 | -1.5550297E-02 | 1.2774164E-02 | -4.2858468E-03 | -2.7637656E-04 | 3.2480745E-04 | 1.2564231E-04 |
| 11 | 0 | 4.5990284E-03 | -4.1208461E-03 | 6.7832681E-04 | 1.1147068E-03 | -6.6155419E-04 | 5.3336356E-05 | 5.4826563E-05 |

| surface | A10 | A11 |
|---|---|---|
| 3 | 4.5271047E-06 | 0 |
| 10 | -8.8036521E-05 | 1.2375992E-05 |
| 11 | -1.7612302E-05 | 1.6483969E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.89 | mm | 0.0196 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
