# Wide-angle lens, 13 elements, 17.16 mm, f/1.83

- lens: US11016274B2/embodiment-4
- source: US11016274B2
- example: Numerical Embodiment 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.16
- f_number: 1.83
- half_field_deg: 51.58
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Fixed focal length lens and image
pickup apparatus". It has 13 elements and 5 aspheric surfaces. The focal length is 17.16 mm at
f/1.83, with a half field of 51.58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1163.304 | 2.32 | 1.51633 / 64.1 | element 1, asphere |
| 2 | 22.678 | 16.36 | air | asphere |
| 3 | 55.976 | 1.88 | 1.9027 / 31 | element 2 |
| 4 | 23.969 | 9.17 | air | asphere |
| 5 | -44.927 | 1.55 | 1.59522 / 67.7 | element 3 |
| 6 | 51.189 | 7.17 | 1.816 / 46.6 | element 4 |
| 7 | -123.517 | 0.5 | air |  |
| 8 | 49.737 | 5.76 | 1.9027 / 31 | element 5, asphere |
| 9 | -104.809 | 2.32 | air |  |
| 10 | 212.838 | 4.41 | 1.883 / 40.8 | element 6 |
| 11 | -46.62 | 1.5 | 1.51742 / 52.4 | element 7 |
| 12 | 19.625 | 4.37 | air |  |
| 13 | -76.613 | 1.3 | 1.54072 / 47.2 | element 8 |
| 14 | 76.613 | 0.2 | air |  |
| 15 | 22.844 | 7.56 | 1.497 / 81.5 | element 9 |
| 16 | -39.053 | 1.29 | air |  |
| 17 | infinity | 2.21 | air | stop |
| 18 | -64.938 | 6.31 | 1.497 / 81.5 | element 10 |
| 19 | -14.794 | 1.28 | 1.8919 / 37.1 | element 11 |
| 20 | -785.602 | 0.19 | air |  |
| 21 | 42.469 | 8.69 | 1.497 / 81.5 | element 12 |
| 22 | -22.898 | 0.2 | air |  |
| 23 | 3778.661 | 3.46 | 1.51633 / 64.1 | element 13, asphere |
| 24 | -41.203 | 40.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.64574E-04 | 1.97328E-05 | -2.35252E-06 | 4.23575E-09 | 5.42797E-09 | -2.10611E-10 | 4.20339E-12 |
| 2 | 0 | 7.78641E-04 | -4.38226E-05 | 7.34157E-06 | -8.91755E-07 | 5.25007E-08 | -9.57961E-10 | -7.63818E-11 |
| 4 | -0.478402 | 0 | 2.00401E-05 | 0 | 7.4782E-08 | 0 | -2.72167E-10 | 0 |
| 8 | -3.08804 | 1.06578E-04 | -5.05584E-05 | 1.43808E-05 | -2.13437E-06 | 1.13428E-07 | 1.17144E-08 | -2.08685E-09 |
| 23 | -183227000 | 0 | -2.13547E-05 | 0 | 2.95168E-08 | 0 | -1.61687E-09 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -1.01582E-13 | 1.62898E-15 | -9.70339E-18 | 1.00686E-18 | 3.42335E-20 | -3.47088E-21 | 5.55518E-23 |
| 2 | 1.83223E-12 | 4.04236E-13 | -2.92323E-14 | 9.641E-16 | -3.7766E-17 | 1.44261E-18 | -2.15386E-20 |
| 4 | 3.92382E-12 | 0 | -8.64942E-15 | 0 | 0 | 0 | 0 |
| 8 | 7.39486E-11 | 7.53361E-12 | -1.01833E-12 | 6.77213E-14 | -3.62864E-15 | 1.39215E-16 | -2.43159E-18 |
| 23 | 2.36512E-11 | 0 | -2.00959E-13 | 0 | 8.81487E-16 | 0 | -1.57627E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.16 | mm | 0.0686 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 40.51 | mm | 0.162 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 51.58 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
