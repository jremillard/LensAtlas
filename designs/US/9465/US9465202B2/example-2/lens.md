# Wide-angle lens, 10 elements, 12.42 mm, f/2.88

- lens: US9465202B2/example-2
- source: US9465202B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.42
- f_number: 2.88
- half_field_deg: 49.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus".
It has 10 elements and 4 aspheric surfaces. The focal length is 12.42 mm at f/2.88, with a half
field of 49.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.679 | 1.28 | 1.62041 / 60.3 | element 1 |
| 2 | 21.755 | 6.18 | air |  |
| 3 | 41.937 | 2.5 | 1.55332 / 71.7 | element 2, asphere |
| 4 | 6.257 | 6.3 | air | asphere |
| 5 | 19.215 | 7.16 | 1.83481 / 42.7 | element 3 |
| 6 | -139.995 | 4 | 1.84666 / 23.8 | element 4 |
| 7 | 536.465 | 3.5 | air |  |
| 8 | infinity | 4 | air | stop |
| 9 | 67.404 | 0.8 | 1.51742 / 52.4 | element 5 |
| 10 | 10.317 | 3.06 | 1.497 / 81.5 | element 6 |
| 11 | 50.345 | 0.15 | air |  |
| 12 | 15.569 | 4.11 | 1.59522 / 67.7 | element 7 |
| 13 | -31.758 | 1.67 | air |  |
| 14 | -52.044 | 3.18 | 1.58312 / 59.4 | element 8, asphere |
| 15 | -17.033 | 0.78 | air | asphere |
| 16 | -22.999 | 1.05 | 1.673 / 38.1 | element 9 |
| 17 | 16.134 | 7.39 | 1.497 / 81.5 | element 10 |
| 18 | -19.673 | 12.07 | air |  |
| 19 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 20 | infinity | -0.003198 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.3098156E-04 | -7.9684527E-05 | 7.4148043E-07 | 2.6442388E-07 | -2.5981708E-09 | -3.8647193E-10 | -1.0143574E-11 |
| 4 | -1 | 7.8944138E-04 | -7.4165233E-05 | 5.5987973E-06 | 1.3540696E-07 | 6.3708343E-09 | -1.5971584E-10 | -3.337189E-11 |
| 14 | -1 | 8.5435899E-04 | -3.5809953E-04 | -3.510836E-04 | 5.0611688E-04 | -2.4268228E-04 | 3.8448718E-05 | 9.5921388E-06 |
| 15 | -1 | 1.7560374E-03 | -2.1654364E-03 | 1.3249362E-03 | -2.6243663E-04 | -5.0645193E-05 | 2.8174416E-05 | -8.5230122E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 2.2413755E-14 | 1.4040389E-14 | 8.1153262E-16 | 3.3705352E-17 | 1.1986022E-18 | 3.8491657E-20 | 1.1171501E-21 |
| 4 | -2.2169599E-12 | -1.0562593E-13 | -4.230506E-15 | -1.5205194E-16 | -5.0758195E-18 | -1.6063042E-19 | -4.88121E-21 |
| 14 | -4.7789463E-06 | 4.4093697E-07 | 1.0955242E-07 | -2.6889473E-08 | 5.1554992E-10 | 4.1805549E-10 | -4.3160704E-11 |
| 15 | -1.1794753E-06 | 1.0703219E-07 | 3.2734371E-08 | -4.431312E-09 | -5.5463435E-10 | 1.0524469E-10 | 4.0137488E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 2.8284968E-23 | 5.6264007E-25 | 3.1461307E-27 | -4.6068896E-28 |
| 4 | -1.4368679E-22 | -4.1224244E-24 | -1.1579251E-25 | -3.1954136E-27 |
| 14 | -6.5726519E-13 | 3.3491667E-13 | -1.8401488E-14 | 2.8240933E-16 |
| 15 | -1.3923536E-12 | 2.3442922E-14 | 7.1987544E-15 | -3.4821496E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.42 | mm | 0.0497 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.92 | mm | 0.0557 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.2 deg | 14.2 | mm | 0.284 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
