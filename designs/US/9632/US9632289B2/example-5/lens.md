# Camera lens, 13 elements, 51.49 mm, f/2.87

- lens: US9632289B2/example-5
- source: US9632289B2
- example: Example 5, TABLE-US-00017 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.49
- f_number: 2.87
- half_field_deg: 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Macro lens system and imaging apparatus". It
has 13 elements and 2 aspheric surfaces. The focal length is 51.49 mm at f/2.87, with a half field
of 15.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 179.8497 | 1.25 | 1.92286 / 18.9 | element 1 |
| 2 | 28.548 | 5.56 | 1.59522 / 67.74 | element 2 |
| 3 | -58.7519 | 0.1 | air |  |
| 4 | 25.3543 | 4 | 1.7725 / 49.47 | element 3, asphere |
| 5 | -442.9125 | 1.6 | air |  |
| 6 | -85.0581 | 1.1 | 1.83441 / 37.28 | element 4 |
| 7 | 20 | 2.44 | air | asphere |
| 8 | -77.2269 | 0.94 | 1.48749 / 70.23 | element 5 |
| 9 | 22.9413 | 2.3 | 2.00272 / 19.32 | element 6 |
| 10 | 41.1307 | 9.36 | air |  |
| 11 | 44.8117 | 3.3 | 1.94595 / 17.98 | element 7 |
| 12 | -111.4703 | 2.87 | air |  |
| 13 | infinity | 11.49 | air | stop |
| 14 | -39.6602 | 0.95 | 1.84666 / 23.78 | element 8 |
| 15 | 28.0205 | 3.82 | 1.6968 / 55.53 | element 9 |
| 16 | -42.7659 | 0.1 | air |  |
| 17 | 193.0801 | 2.51 | 1.883 / 40.76 | element 10 |
| 18 | -51.9041 | 4.66 | air |  |
| 19 | 50.9718 | 2.25 | 2.001 / 29.13 | element 11 |
| 20 | 262.2396 | 1.9 | air |  |
| 21 | -68.9635 | 1 | 1.84666 / 23.78 | element 12 |
| 22 | 22.457 | 2.12 | air |  |
| 23 | 25.2211 | 3.9 | 1.63854 / 55.38 | element 13 |
| 24 | 200 | 1 | air |  |
| 25 | infinity | 1.22 | 1.5168 / 64.2 |  |
| 26 | infinity | 23.56 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.48661455 | 6.611039E-06 | -8.0283059E-06 | 3.6249458E-06 | -5.1415724E-07 | -1.5062908E-07 | 7.9288876E-08 | -1.5293846E-08 |
| 7 | -1.034263276 | 1.1803026E-05 | -1.10861E-06 | 2.0576555E-06 | -9.7101011E-08 | -1.5395276E-08 | -5.2136672E-11 | 1.306642E-10 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 4 | 1.5379783E-09 | -8.2719682E-11 | 4.084703E-12 | -5.7576345E-13 | 6.1591231E-14 | -3.0889652E-15 | 5.9154442E-17 |
| 7 | 1.6183771E-11 | -8.3208974E-13 | -9.1211905E-14 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.49 | mm | 0.206 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
