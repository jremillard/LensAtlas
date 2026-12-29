# Camera lens, 6 elements, 10.13 mm

- lens: US9753256B2/example-9
- source: US9753256B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.13
- f_number: 1.66
- half_field_deg: 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 2 aspheric surfaces. The focal length is 10.13 mm.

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
- Half field: 17.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.5 | 1.3 | 1.5891 / 61.1 | element 1 |
| 2 | 5.5925 | 1.72764 | air |  |
| 3 | 9.7899 | 2.5 | 1.5176 / 63.5 | element 2, asphere |
| 4 | -16.8921 | 0.2 | air | asphere |
| 5 | 6.3624 | 2.65 | 1.883 / 40.8 | element 3 |
| 6 | 15.1443 | 0.66785 | air |  |
| 7 | infinity | 0.30067 | air | stop |
| 8 | -61.9457 | 0.70003 | 1.9229 / 18.9 | element 4 |
| 9 | 5.1062 | 0.96162 | air |  |
| 10 | -12.815 | 2.45384 | 1.8348 / 42.7 | element 5 |
| 11 | -7.1081 | 0.2 | air |  |
| 12 | 7.969 | 2.30002 | 1.618 / 63.3 | element 6 |
| 13 | -143.2444 | 5.43417 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.2782116 | -1.36693E-03 | 1.3835279E-03 | -9.0882039E-04 | 1.6359548E-04 | 1.9568894E-04 | -1.5386793E-04 | 4.1918986E-05 |
| 4 | -3.129809 | -9.9218022E-04 | 7.3431062E-04 | -7.3135958E-04 | 1.7691122E-04 | 5.702785E-06 | -2.2950808E-05 | 7.1230757E-06 |

| surface | A10 |
|---|---|
| 3 | -4.1408207E-06 |
| 4 | -8.3258305E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.13 | mm | 0.0405 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
