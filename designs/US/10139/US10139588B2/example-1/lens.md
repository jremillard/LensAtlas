# Camera lens, 11 elements, 12.307 mm, f/1.85

- lens: US10139588B2/example-1
- source: US10139588B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.307
- f_number: 1.85
- half_field_deg: 24.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and optical apparatus". It has
11 elements and 2 aspheric surfaces. The focal length is 12.307 mm at f/1.85, with a half field of
24.9 degrees.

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
- Half field: 24.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.79124 | 1.533 | 1.85026 / 32.28 | element 1 |
| 2 | 10.32952 | 2 | air |  |
| 3 | 24.16424 | 2 | 1.56867 / 58.27 | element 2, asphere |
| 4 | 8.20996 | 5.897 | air | asphere |
| 5 | 26.81718 | 4.944 | 1.83481 / 42.72 | element 3 |
| 6 | -14.93757 | 1.01 | 1.51742 / 52.42 | element 4 |
| 7 | -2208.94041 | 5.648 | air |  |
| 8 | -81.14054 | 2.324 | 1.713 / 53.85 | element 5 |
| 9 | -24.91906 | 1.01 | 1.58144 / 40.75 | element 6 |
| 10 | 205.2588 | 3.932 | air |  |
| 11 | infinity | 2.576 | air | stop |
| 12 | 21.82624 | 3.338 | 1.713 / 53.85 | element 7 |
| 13 | -76.59268 | 0.804 | air |  |
| 14 | 30.06631 | 1.132 | 1.64769 / 33.8 | element 8 |
| 15 | 13.03395 | 1.217 | air |  |
| 16 | infinity | 3.94 | 1.59522 / 67.72 | element 9 |
| 17 | -8.985 | 1 | 1.80518 / 25.43 | element 10 |
| 18 | -20.01899 | 0.431 | air |  |
| 19 | 31.79529 | 2.475 | 1.83481 / 42.72 | element 11 |
| 20 | -612.26782 | 13 | air |  |
| 21 | infinity | 1 | 1.51633 / 64.14 |  |
| 22 | infinity | 1.649 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.7936801E-20 | 5.3979799E-05 | 1.2332743E-05 | -3.1352893E-06 | 1.079033E-07 | -1.0822135E-07 | -4.0678223E-08 |
| 4 | 0 | -8.7378664E-19 | -4.4609204E-04 | 5.3901902E-04 | -2.8685627E-04 | 4.65773E-05 | 1.429099E-05 | -6.5877097E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 1.7356681E-08 | 1.7051573E-09 | -7.488792E-10 | -3.4454668E-11 | 1.6395034E-11 | 3.8013376E-13 | -1.9821116E-13 |
| 4 | 2.1170807E-07 | 2.7345487E-07 | -3.1055839E-08 | -5.7850596E-09 | 9.7702793E-10 | 6.8663416E-11 | -1.5462937E-11 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -2.2031011E-15 | 1.2601411E-15 | 5.2629584E-18 | -3.2932877E-18 |
| 4 | -4.4350844E-13 | 1.3003699E-13 | 1.2384936E-15 | -4.7070135E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.307 | mm | 0.0492 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.9 deg | 5.5 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 5.74261): a real chief ray at the printed half angle lands at
  5.75 mm (example 5 reaches 5.5 at 19.2 deg), in all five examples; 2ω and Ymax do not agree in the
  patent.
