# Zoom lens, 7 elements, 21.9 to 56.3 mm, f/5.1 to 7.1

- lens: US6181484B1/example-2
- source: US6181484B1
- example: Tables 4 to 6 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.9 to 56.3
- f_number: 5.1 to 7.1
- half_field_deg: 38.25 to 17.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Compact two-group wide-angle zoom
lens". It has 7 elements and 5 aspheric surfaces. The focal length is 21.9 to 56.3 mm at f/5.1 to
7.1, with a half field of 38.25 to 17.05 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 21.9 | 5.1 | 38.25 | 6.2 | 4.401181 |
| 2 | 56.3 | 7.1 | 17.05 | 0.81 | 33.33237 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.708 | 1.48 | 1.84665 / 23.9 | element 1 |
| 2 | -15.135 | 0.1 | air |  |
| 3 | 16.404 | 2.37 | 1.58913 / 61.2 | element 2, asphere |
| 4 | 46.546 | 2.97 | air | asphere |
| 5 | infinity | 1.79 | 1.713 / 53.9 | element 3 |
| 6 | -47.171 | 0.1 | air |  |
| 7 | 23.589 | 2.6 | 1.497 / 81.6 | element 4 |
| 8 | -19.691 | d8 | air | asphere |
| 9 | -13.589 | 1.45 | 1.49023 / 57.5 | element 5, asphere |
| 10 | -19.816 | 0.1 | air | asphere |
| 11 | -148.331 | 1.5 | 1.80518 / 25.5 | element 6 |
| 12 | -40.867 | 3.22 | air |  |
| 13 | -7.363 | 1.06 | 1.8155 / 44.4 | element 7 |
| 14 | -28.44 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.66841 | -5.19751E-05 | 4.1842E-06 | 1.2019E-10 | 5.92432E-11 |
| 4 | 0.4008 | 9.42627E-06 | 6.48259E-06 | 1.50816E-08 | 6.08265E-10 |
| 8 | 4.29571 | 1.30363E-04 | 8.02987E-07 | -4.03351E-08 | -5.55055E-10 |
| 9 | 2.49034 | 7.35446E-04 | 5.06607E-07 | -8.60922E-09 | -1.48502E-09 |
| 10 | 7.74971 | 4.89314E-04 | 4.32118E-07 | -8.11576E-08 | 1.5577E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.9 | mm | 0.0876 | printed | Tables 4 to 6 in text.md |
| f_2 | focal length | position 2 | 56.3 | mm | 0.225 | printed | Tables 4 to 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the glass of surface 7 is printed as 1.49530. It is taken as 1.49700, the index that
  belongs to the Abbe number 81.6; with it both focal lengths follow within 0.1 % (1.3 % off with
  the printed one).
- C of surface 3 is printed as "1.20190 x 10^-1", a digit of the exponent is lost. It is taken as
  1.2019E-10; example 1 prints 1.85E-10 there.
- The stop lies between surfaces 4 and 5, in front of the second part of the first lens group. The
  patent does not print the place.
- The patent's formula has 1 - k in place of 1 + K, so K here is k - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
