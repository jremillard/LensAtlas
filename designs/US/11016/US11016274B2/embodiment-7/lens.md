# Wide-angle lens, 14 elements, 18.81 mm, f/1.83

- lens: US11016274B2/embodiment-7
- source: US11016274B2
- example: Numerical Embodiment 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.81
- f_number: 1.83
- half_field_deg: 48.99
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Fixed focal length lens and image
pickup apparatus". It has 14 elements and 5 aspheric surfaces. The focal length is 18.81 mm at
f/1.83, with a half field of 48.99 degrees.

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
- Half field: 48.99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 376.34 | 2.32 | 1.51633 / 64.1 | element 1, asphere |
| 2 | 24.486 | 15.23 | air | asphere |
| 3 | 68.969 | 1.88 | 1.9027 / 31 | element 2 |
| 4 | 27.204 | 9.37 | air | asphere |
| 5 | -38.405 | 1.55 | 1.59522 / 67.7 | element 3 |
| 6 | 72.985 | 7.6 | 1.816 / 46.6 | element 4 |
| 7 | -62.496 | 0.5 | air |  |
| 8 | 43.393 | 5.53 | 1.9027 / 31 | element 5, asphere |
| 9 | -381.271 | 2.06 | air |  |
| 10 | 438.306 | 4.04 | 1.883 / 40.8 | element 6 |
| 11 | -46.62 | 1.5 | 1.51742 / 52.4 | element 7 |
| 12 | 19.625 | 4.62 | air |  |
| 13 | -76.613 | 1.48 | 1.54072 / 47.2 | element 8 |
| 14 | 76.613 | 1.07 | air |  |
| 15 | 23.574 | 8.42 | 1.497 / 81.5 | element 9 |
| 16 | -36.61 | 1.11 | air |  |
| 17 | infinity | 2.5 | air | stop |
| 18 | -44.58 | 6.34 | 1.497 / 81.5 | element 10 |
| 19 | -15.174 | 1.28 | 1.8919 / 37.1 | element 11 |
| 20 | -99.612 | 0.23 | air |  |
| 21 | 41.974 | 8.64 | 1.497 / 81.5 | element 12 |
| 22 | -25.222 | 0.2 | air |  |
| 23 | 2782.761 | 3.9 | 1.51633 / 64.1 | element 13, asphere |
| 24 | -33.807 | 1 | air |  |
| 25 | -1032.087 | 1 | 1.51742 / 52.4 | element 14 |
| 26 | 79.651 | 39.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.5414E-04 | 2.38594E-06 | -1.51957E-06 | 2.18938E-08 | 4.19701E-09 | -2.20786E-10 | 5.1545E-12 |
| 2 | 0 | 7.88455E-04 | -6.55286E-05 | 9.06413E-06 | -1.0449E-06 | 6.1348E-08 | -9.65226E-10 | -8.23057E-11 |
| 4 | -1.13672 | 0 | 2.13266E-05 | 0 | 8.10213E-08 | 0 | -5.74533E-10 | 0 |
| 8 | -0.913025 | 1.25816E-04 | -5.51588E-05 | 1.48419E-05 | -2.2131E-06 | 1.23284E-07 | 1.13754E-08 | -2.14095E-09 |
| 23 | -69158500 | 0 | -2.77923E-05 | 0 | 4.33847E-08 | 0 | -1.65159E-09 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -9.68907E-14 | 7.97491E-16 | -1.18541E-18 | 1.97071E-18 | 3.19021E-20 | -5.75481E-21 | 1.07902E-22 |
| 2 | 1.61035E-12 | 4.03093E-13 | -2.84591E-14 | 9.97239E-16 | -3.95741E-17 | 1.30232E-18 | -1.56662E-20 |
| 4 | 4.586E-12 | 0 | -8.65942E-15 | 0 | 0 | 0 | 0 |
| 8 | 7.63159E-11 | 7.93337E-12 | -1.03447E-12 | 6.62436E-14 | -3.59192E-15 | 1.43735E-16 | -2.58239E-18 |
| 23 | 2.15985E-11 | 0 | -1.64462E-13 | 0 | 6.49421E-16 | 0 | -1.04017E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.81 | mm | 0.0752 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.52 | mm | 0.158 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 48.99 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
