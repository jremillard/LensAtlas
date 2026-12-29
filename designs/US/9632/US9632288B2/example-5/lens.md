# Camera lens, 6 elements, 4.97 mm

- lens: US9632288B2/example-5
- source: US9632288B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.97
- f_number: 1.8
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 2 aspheric surfaces. The focal length is 4.97 mm.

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
- Half field: 26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.6846 | 1.79993 | 1.7725 / 49.6 | element 1 |
| 2 | 3.0989 | 1.90007 | air |  |
| 3 | 15.2582 | 2.20002 | 1.8061 / 40.9 | element 2, asphere |
| 4 | -31.9108 | 0.93962 | air | asphere |
| 5 | infinity | 0.75008 | air | stop |
| 6 | 33.854 | 1.16473 | 1.9591 / 17.5 | element 3 |
| 7 | 9.9867 | 0.50176 | air |  |
| 8 | -55 | 2.59991 | 1.883 / 40.8 | element 4 |
| 9 | -6.0861 | 0.10724 | air |  |
| 10 | 7.269 | 4.17639 | 1.618 / 63.3 | element 5 |
| 11 | -8.2021 | 0.85007 | air |  |
| 12 | -7.4959 | 0.85007 | 1.9591 / 17.5 | element 6 |
| 13 | -79.7461 | 0.7 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.64199 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 |
|---|---|---|---|---|---|
| 3 | 0 | -5.9813455E-05 | -2.1204534E-05 | -2.5874152E-06 | 2.8478921E-07 |
| 4 | 0 | 3.2449802E-04 | 4.7307619E-05 | -1.3569078E-06 | 6.0244276E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.97 | mm | 0.0199 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
