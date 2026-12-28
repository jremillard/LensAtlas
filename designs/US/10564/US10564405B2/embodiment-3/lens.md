# Wide-angle lens, 7 elements, 1.9 mm, f/2.17

- lens: US10564405B2/embodiment-3
- source: US10564405B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.9
- f_number: 2.17
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electronics Co., Ltd. from the patent "Super wide-angle optical
system". It has 7 elements and 8 aspheric surfaces. The focal length is 1.9 mm at f/2.17, with a
half field of 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.815 | 1 | 1.835 / 42.72 | element 1 |
| 2 | 6.446 | 2.76 | air |  |
| 3 | 83 | 0.75 | 1.74 / 49.1 | element 2, asphere |
| 4 | 4.5 | 3.68 | air | asphere |
| 5 | -6.802 | 3.28 | 1.818 / 24.2 | element 3, asphere |
| 6 | -8.401 | 0.25 | air | asphere |
| 7 | 11.188 | 3.23 | 1.805 / 40.9 | element 4, asphere |
| 8 | -8.05 | 1.24 | air | asphere |
| 9 | infinity | 1 | air | stop in the patent, stop |
| 10 | 6.574 | 1.06 | 1.773 / 49.62 | element 5 |
| 11 | -4.553 | 0.4 | 1.923 / 20.88 | element 6 |
| 12 | 5.492 | 0.36 | air |  |
| 13 | 12.391 | 1.17 | 1.74 / 49.1 | element 7, asphere |
| 14 | -6.442 | 1.89 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.5 | 1.517 / 64.2 |  |
| 18 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.700544E-03 | -1.023635E-04 | 1.898112E-06 | -1.211579E-08 |
| 4 | -1 | 3.80709E-03 | 1.987742E-04 | -1.463066E-05 | 1.758136E-07 |
| 5 | 0 | -2.691462E-03 | 1.159825E-04 | 1.251088E-06 | 0 |
| 6 | 0 | 9.469219E-04 | 1.127789E-04 | 3.405438E-07 | 0 |
| 7 | 0 | 7.819787E-04 | 7.981969E-05 | -5.219877E-06 | 0 |
| 8 | 0 | 3.694638E-04 | 2.788199E-05 | -2.070721E-06 | 0 |
| 13 | 0 | -1.881749E-03 | 9.691677E-04 | -2.83368E-05 | 0 |
| 14 | 0 | 1.230888E-03 | 3.798748E-04 | 7.461032E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.9 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
