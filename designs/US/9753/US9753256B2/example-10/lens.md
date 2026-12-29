# Camera lens, 6 elements, 10.23 mm

- lens: US9753256B2/example-10
- source: US9753256B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.23
- f_number: 1.6
- half_field_deg: 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 2 aspheric surfaces. The focal length is 10.23 mm.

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
| 1 | 13.5 | 1.30006 | 1.5891 / 61.1 | element 1 |
| 2 | 5.6904 | 1.70676 | air |  |
| 3 | 9.4726 | 2.50004 | 1.5154 / 60.8 | element 2, asphere |
| 4 | -19.2557 | 0.20001 | air | asphere |
| 5 | 6.2584 | 2.64972 | 1.883 / 40.8 | element 3 |
| 6 | 15.1671 | 0.62167 | air |  |
| 7 | infinity | 0.30029 | air | stop |
| 8 | -104.8557 | 0.7002 | 1.9229 / 18.9 | element 4 |
| 9 | 4.9025 | 1.00333 | air |  |
| 10 | -13.0052 | 2.50732 | 1.816 / 46.6 | element 5 |
| 11 | -7.2984 | 0.2001 | air |  |
| 12 | 7.6082 | 2.3 | 1.618 / 63.3 | element 6 |
| 13 | -208.1164 | 5.40622 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.7376609 | -1.7902978E-03 | 1.7131125E-03 | -5.9608603E-04 | -3.0012262E-04 | 4.6972344E-04 | -2.2700314E-04 | 4.9658469E-05 |
| 4 | -3.6077879 | -5.9373974E-04 | -2.6101005E-05 | -9.0765188E-04 | 1.0880323E-03 | -6.2474546E-04 | 1.771281E-04 | -2.4032274E-05 |

| surface | A10 |
|---|---|
| 3 | -4.2290159E-06 |
| 4 | 1.123569E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.23 | mm | 0.0409 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
