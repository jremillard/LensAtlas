# Wide-angle lens, 12 elements, 20.5 mm, f/1.45

- lens: US9753250B2/example-18
- source: US9753250B2
- example: Example 18, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.5
- f_number: 1.45
- half_field_deg: 49.54
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Wide angle lens and image pickup apparatus
using the same". It has 12 elements and 7 aspheric surfaces. The focal length is 20.5 mm at f/1.45,
with a half field of 49.54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.54 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.016 | 2 | 1.48749 / 70.23 | element 1 |
| 2 | 31.712 | 14.59 | air |  |
| 3 | 58.19 | 1.5 | 1.497 / 81.54 | element 2 |
| 4 | 28.972 | 11.9 | air |  |
| 5 | 98.042 | 1.5 | 1.48749 / 70.23 | element 3 |
| 6 | 31.501 | 13.79 | air | asphere |
| 7 | 46.588 | 6.65 | 2.00069 / 25.46 | element 4 |
| 8 | 268.039 | 1.07 | air |  |
| 9 | 27.216 | 1.5 | 1.56732 / 42.82 | element 5 |
| 10 | 20.354 | 17.6 | air |  |
| 11 | -112.436 | 1.5 | 1.85478 / 24.8 | element 6 |
| 12 | 30.64 | 7.8 | 1.72916 / 54.68 | element 7 |
| 13 | -115.778 | 0.2 | air |  |
| 14 | 48.365 | 7.66 | 1.72903 / 54.04 | element 8, asphere |
| 15 | -43.179 | 1 | air | asphere |
| 16 | infinity | 4 | air | stop |
| 17 | 136.798 | 1.5 | 1.58313 / 59.38 | element 9, asphere |
| 18 | 32.451 | 12.91 | air | asphere |
| 19 | -248.222 | 4 | 1.72903 / 54.04 | element 10, asphere |
| 20 | -40.931 | 0.2 | air | asphere |
| 21 | 86.409 | 8.05 | 1.72916 / 54.68 | element 11 |
| 22 | -36.135 | 0.2 | air |  |
| 23 | -127.225 | 1.5 | 1.59551 / 39.24 | element 12 |
| 24 | 26.982 | 19.88 | air |  |
| 25 | infinity | 2.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -2.40663E-06 | 5.41445E-11 | -5.70662E-12 |
| 14 | 0 | -3.8902E-06 | -2.42494E-09 | 1.93231E-12 |
| 15 | 0 | 2.93623E-06 | -5.54643E-09 | 0 |
| 17 | 0 | 4.46979E-06 | -2.11402E-08 | 0 |
| 18 | 0 | 8.5318E-06 | -2.22481E-08 | 9.41289E-13 |
| 19 | 0 | -6.99708E-06 | 2.922E-09 | -2.73585E-11 |
| 20 | 0 | 6.238E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.5 | mm | 0.082 | printed | TABLE-US-00018 or the text next to it |
| ih | image height of the chief ray, magnitude | 49.54 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
