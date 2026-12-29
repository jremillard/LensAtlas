# Camera lens, 7 elements, 4.85 mm

- lens: US9507127B2/example-7
- source: US9507127B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.85
- f_number: 1.5
- half_field_deg: 34.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements and 3 aspheric surfaces. The focal length is 4.85 mm.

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
- Half field: 34.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.2002 | 0.8 | 1.755 / 52.3 | element 1 |
| 2 | 3.6961 | 1.9 | air |  |
| 3 | 55.0693 | 2.2229 | 1.6889 / 31.1 | element 2, asphere |
| 4 | -12.7671 | 0.3 | air |  |
| 5 | 29.9751 | 3.8589 | 1.618 / 63.3 | element 3 |
| 6 | -6.0355 | 0.2 | air |  |
| 7 | infinity | 0.7499 | air | stop |
| 8 | -6.4492 | 1 | 1.7847 / 26.3 | element 4 |
| 9 | 15.1017 | 0.6 | air |  |
| 10 | 200.2246 | 2.6815 | 1.6935 / 53.2 | element 5, asphere |
| 11 | -6.0645 | 0.1072 | air | asphere |
| 12 | 6.6032 | 3.4 | 1.618 / 63.3 | element 6 |
| 13 | -7.3535 | 1.0969 | air |  |
| 14 | -4.9733 | 0.8502 | 1.7847 / 26.3 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.24085 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 9.8386231E-03 | -1.8422509E-02 | 1.7331268E-02 | -8.4402051E-03 | 1.4935082E-03 | 3.3546519E-04 | -1.7887601E-04 |
| 10 | 0 | -1.9755946E-03 | 2.4058701E-03 | -2.7371272E-03 | 1.1100397E-03 | -2.1077791E-04 | -3.589396E-05 | 3.2091205E-05 |
| 11 | 0 | 5.4668551E-03 | -8.6913399E-03 | 6.2846647E-03 | -1.9831987E-03 | -5.4269565E-05 | 1.4801958E-04 | 6.527676E-06 |

| surface | A10 | A11 |
|---|---|---|
| 3 | 2.074478E-05 | 0 |
| 10 | -1.4897266E-05 | 2.8050963E-06 |
| 11 | -1.7042864E-05 | 2.7217627E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.85 | mm | 0.0194 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
