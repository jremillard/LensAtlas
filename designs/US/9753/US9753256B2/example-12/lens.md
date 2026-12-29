# Camera lens, 6 elements, 9.96 mm

- lens: US9753256B2/example-12
- source: US9753256B2
- example: Example 12, TABLE-US-00012 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.96
- f_number: 1.8
- half_field_deg: 12.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 2 aspheric surfaces. The focal length is 9.96 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.4616 | 1.70006 | 1.5891 / 61.1 | element 1 |
| 2 | 5.5765 | 1.50002 | air |  |
| 3 | -1600.0989 | 2.25002 | 1.618 / 63.3 | element 2 |
| 4 | -13.2059 | 0.1 | air |  |
| 5 | 5.5969 | 2.50026 | 1.8061 / 40.9 | element 3, asphere |
| 6 | 14.1507 | 0.84998 | air | asphere |
| 7 | infinity | 0.2 | air | stop |
| 8 | 893.9375 | 0.84997 | 1.9229 / 18.9 | element 4 |
| 9 | 5.3658 | 0.80001 | air |  |
| 10 | -11.6782 | 2.89999 | 1.883 / 40.8 | element 5 |
| 11 | -7.2508 | 0.10001 | air |  |
| 12 | 8.1201 | 2.29998 | 1.618 / 63.3 | element 6 |
| 13 | -80 | 5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.35329 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 5 | -1 | -2.2560817E-04 | 2.275377E-03 | -1.9585518E-03 | 1.0995384E-03 | -2.8829049E-04 | 3.0696346E-05 |
| 6 | -1 | 3.4855282E-03 | -7.9891535E-03 | 7.9992678E-03 | -4.0367159E-03 | 9.8125289E-04 | -8.8533321E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.96 | mm | 0.0398 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
