# Camera lens, 5 elements, 5.66 mm

- lens: US8670192B2/example-3
- source: US8670192B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.66
- f_number: 1.6
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 5.66 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.8732 | 1.4375 | 1.58913 / 61.1 | element 1 |
| 2 | 4.1704 | 2.5882 | air |  |
| 3 | 9.6571 | 4.1894 | 1.7725 / 49.6 | element 2 |
| 4 | -8.0848 | 0.8425 | air |  |
| 5 | infinity | 2.4039 | air | stop |
| 6 | -3.6498 | 0.8414 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 8.0394 | 0.1803 | air | asphere |
| 8 | 5.0595 | 2.0273 | 1.53389 / 56 | element 4, asphere |
| 9 | -6.8684 | 0.2404 | air | asphere |
| 10 | 8.043 | 1.9232 | 1.53389 / 56 | element 5, asphere |
| 11 | -17.3958 | 4.8079 | air | asphere |
| 12 | infinity | 0.601 | 1.5168 / 64.2 |  |
| 13 | infinity | 1.939 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 1.8103973E-03 | -4.593792E-04 | -1.5305922E-04 | 4.204002E-06 | 1.4878858E-05 | 5.5843645E-06 | -9.0963383E-06 |
| 7 | -1 | -9.8500762E-04 | -9.282615E-04 | -1.4349474E-04 | 2.7421138E-05 | -1.5126228E-07 | -5.4907272E-05 | 1.7736183E-05 |
| 8 | -4.1504 | -5.1313165E-05 | 2.0519489E-03 | 2.5211976E-05 | -1.9168902E-05 | -7.1722144E-06 | -6.2697628E-07 | -3.3842052E-06 |
| 9 | -6.247 | -2.7391151E-03 | -2.6653303E-04 | -8.2752921E-06 | 1.1257296E-04 | 2.230524E-05 | 1.2367841E-05 | 0 |
| 10 | -1 | -2.9066131E-03 | -2.7316084E-04 | -2.7034027E-05 | -5.7440108E-06 | 1.2514596E-05 | 1.4305247E-05 | 0 |
| 11 | -1 | 2.3667547E-03 | 1.0136395E-04 | -7.9998417E-05 | -4.3871636E-05 | 8.0042145E-06 | 2.3254611E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -1.2982838E-06 |
| 7 | -2.749841E-06 |
| 8 | 1.4070489E-06 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.66 | mm | 0.0226 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
