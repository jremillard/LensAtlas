# Camera lens, 14 elements, 56.68 mm, f/3.61

- lens: US10095009B2/example-4
- source: US10095009B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.68
- f_number: 3.61
- half_field_deg: 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 2 aspheric surfaces. The focal length is 56.68 mm at f/3.61, with a half field of 13.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.3712 | 4.3 | 1.6516 / 58.55 | element 1 |
| 2 | infinity | 0.1 | air |  |
| 3 | 101.4983 | 1.71 | 1.60342 / 38.03 | element 2 |
| 4 | 39.7747 | 7.1 | 1.497 / 81.54 | element 3 |
| 5 | 486.9366 | 13.028 | air |  |
| 6 | -300.8962 | 0.849 | 1.7859 / 44.2 | element 4 |
| 7 | 19.1063 | 2.35 | 1.92286 / 20.88 | element 5 |
| 8 | 39.7031 | 2.25 | air |  |
| 9 | -41.8883 | 0.8 | 1.883 / 40.76 | element 6 |
| 10 | -2224.2981 | 16.834 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 30.8848 | 3.2 | 1.72777 / 40.33 | element 7, asphere |
| 13 | 120.0291 | 6.525 | air | asphere |
| 14 | 47.8237 | 5.75 | 1.43387 / 95.2 | element 8 |
| 15 | -25.9999 | 0.3 | air |  |
| 16 | 35.5584 | 1 | 1.84666 / 23.78 | element 9 |
| 17 | 18.7906 | 6.405 | air |  |
| 18 | 28.262 | 3.91 | 1.757 / 47.82 | element 10 |
| 19 | -39.389 | 0.85 | 1.801 / 34.97 | element 11 |
| 20 | 116.4153 | 13.274 | air |  |
| 21 | infinity | 3.471 | 1.92286 / 18.9 | element 12 |
| 22 | -66.4719 | 1 | 1.6968 / 55.53 | element 13 |
| 23 | 26.5775 | 7.425 | air |  |
| 24 | infinity | 4 | 1.48749 / 70.23 | element 14 |
| 25 | -63.0439 | 18.923 | air |  |
| 26 | infinity | 0.59 | 1.54763 / 54.98 |  |
| 27 | infinity | 0.81 | air |  |
| 28 | infinity | 1.45 | 1.54763 / 54.98 |  |
| 29 | infinity | 0.5 | air |  |
| 30 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 31 | infinity | 1.126 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 12 | 0 | -1.6440506E-05 | 5.0367616E-06 | -3.961175E-06 | 4.3794978E-07 | -1.7425799E-08 | -1.1999814E-09 | 9.676761E-11 |
| 13 | 0 | -5.4776968E-06 | 1.479744E-05 | -3.3004011E-07 | -2.6623016E-07 | 4.3347529E-08 | -3.9578833E-10 | -3.4714288E-10 |

| surface | A10 |
|---|---|
| 12 | -5.6498891E-12 |
| 13 | 1.4083276E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.68 | mm | 0.227 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
