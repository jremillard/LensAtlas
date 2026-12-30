# Camera lens, 6 elements, 24.09 mm, f/2.42

- lens: US7443612B2/embodiment-3
- source: US7443612B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.09
- f_number: 2.42
- half_field_deg: 41.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Compact large aperture wide-angle lens and
camera including compact large aperture wide-angle lens". It has 6 elements and 4 aspheric surfaces.
The focal length is 24.09 mm at f/2.42, with a half field of 41.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 1.03 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.72 | 1.9 | 1.80518 / 25.5 | element 1 |
| 2 | -143.03 | 0.2 | air |  |
| 3 | 10.52 | 4.61 | 1.72916 / 54.7 | element 2 |
| 4 | -596.1 | 2.53 | air |  |
| 5 | -44.69 | 1.2 | 1.68458 / 31.1 | element 3, asphere |
| 6 | 195.43 | 1.91 | air | asphere |
| 7 | -39.26 | 3.63 | 1.744 / 44.9 | element 4 |
| 8 | -12.42 | 1.85 | air |  |
| 9 | -624.66 | 3 | 1.49023 / 57.5 | element 5, asphere |
| 10 | 1284.95 | 1.74 | air | asphere |
| 11 | -12.85 | 1 | 1.54814 / 45.8 | element 6 |
| 12 | 131.66 | 7.852273 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 5 | -1.0867823 | 8.4925121E-05 | -6.3368879E-04 | 3.9748866E-05 | 1.1784829E-05 | -3.3611806E-06 | 5.1150505E-07 | 5.7792872E-09 |
| 6 | -1.1761525 | 2.0417571E-04 | -3.3849087E-04 | 9.1067197E-05 | -1.8592588E-05 | 6.2185027E-06 | -4.9447108E-07 | -1.5816336E-08 |
| 9 | -1.7463097 | 1.8443179E-03 | -1.3927889E-03 | 2.8421979E-04 | -3.2450596E-05 | -9.9636202E-07 | 6.3377599E-07 | -5.6679265E-08 |
| 10 | 0.1897716 | 2.1544101E-03 | -1.1283663E-03 | 1.2651211E-04 | -1.0681025E-05 | 1.3411412E-06 | -3.0533537E-07 | 3.4302728E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 5 | -4.7493293E-09 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 3.7262411E-09 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 2.3437470E-09 | -1.1539360E-10 | 8.2513151E-13 | -2.1214361E-14 | 1.9609618E-14 | 2.8407276E-15 | 2.2586692E-16 |
| 10 | -1.4935165E-09 | 1.8671721E-11 | -1.2599477E-12 | 6.0150785E-15 | 1.7544546E-16 | -3.2399074E-16 | -1.0113955E-17 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 5 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 |
| 9 | 1.1479230E-17 | -1.3398578E-19 | -1.4822994E-19 | -1.7775090E-20 |
| 10 | -1.0023839E-18 | -3.1733698E-20 | -1.4082113E-21 | 6.4196247E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.09 | mm | 0.0964 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 7.85 | mm | 0.0314 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text puts the stop 1.50 mm in front of surface 5.
