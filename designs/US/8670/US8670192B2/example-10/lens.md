# Camera lens, 5 elements, 4.39 mm

- lens: US8670192B2/example-10
- source: US8670192B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.39
- f_number: 1.8
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 4.39 mm.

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
- Half field: 29.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.3614 | 1.196 | 1.58913 / 61.1 | element 1 |
| 2 | 3.2384 | 2.1398 | air |  |
| 3 | 7.6293 | 3.4858 | 1.804 / 46.6 | element 2 |
| 4 | -6.5984 | 0.9013 | air |  |
| 5 | infinity | 1.8113 | air | stop |
| 6 | -3.052 | 0.7 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 6.9639 | 0.15 | air | asphere |
| 8 | 4.6065 | 1.7582 | 1.53389 / 56 | element 4, asphere |
| 9 | -5.3413 | 0.2 | air | asphere |
| 10 | 5.8964 | 1.682 | 1.53389 / 56 | element 5, asphere |
| 11 | -16.6937 | 4 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.7139 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 2.0722181E-03 | -1.2362155E-03 | -6.1834968E-04 | -7.8133295E-05 | 4.6035219E-05 | 3.285482E-05 | -3.1171885E-05 |
| 7 | -1 | -1.7812604E-03 | -1.6535624E-03 | -3.3775493E-04 | 1.3913228E-04 | 4.9807935E-05 | -2.2114935E-04 | 7.7273291E-05 |
| 8 | -4.1504 | -4.5711547E-04 | 3.5222935E-03 | 5.2499046E-05 | -3.4015944E-05 | -1.5481925E-05 | -1.9392023E-06 | -1.5712458E-05 |
| 9 | -6.247 | -2.6909203E-03 | -4.1504499E-04 | -1.9663766E-06 | 3.0684511E-04 | 6.5483691E-05 | 2.4460013E-05 | 0 |
| 10 | -1 | -2.4699929E-03 | -1.9346358E-04 | -3.8738403E-05 | -2.1593064E-05 | 3.0838719E-05 | 4.5327337E-05 | 0 |
| 11 | -1 | 2.2235938E-03 | 1.2193945E-04 | -1.1982907E-04 | -8.5511696E-05 | 2.5384594E-05 | 7.6931898E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -3.649551E-06 |
| 7 | -1.4400348E-05 |
| 8 | 5.3320077E-06 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.39 | mm | 0.0176 | printed | TABLE-US-00010 or the text next to it |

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
