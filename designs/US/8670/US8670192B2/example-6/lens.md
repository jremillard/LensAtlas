# Camera lens, 5 elements, 4.48 mm

- lens: US8670192B2/example-6
- source: US8670192B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.48
- f_number: 1.8
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 4.48 mm.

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
- Half field: 30.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.4152 | 1.196 | 1.58913 / 61.1 | element 1 |
| 2 | 3.9272 | 1.7728 | air |  |
| 3 | 6.7094 | 3.486 | 1.883 / 40.8 | element 2 |
| 4 | -9.6591 | 0.1243 | air |  |
| 5 | infinity | 1.6734 | air | stop |
| 6 | -3.4475 | 0.7 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 4.7314 | 0.15 | air | asphere |
| 8 | 4.1986 | 1.9081 | 1.53389 / 56 | element 4, asphere |
| 9 | -5.1062 | 0.2 | air | asphere |
| 10 | 4.1916 | 1.4002 | 1.53389 / 56 | element 5, asphere |
| 11 | 85 | 4 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 1.3076 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 2.9478181E-03 | -1.8432237E-04 | -3.2377537E-04 | -3.1452938E-05 | 3.8022394E-05 | 2.4576833E-05 | -3.6418063E-05 |
| 7 | -1 | -1.4104309E-03 | -1.5237875E-03 | -1.6840365E-04 | 8.337483E-05 | -4.6956476E-05 | -1.6979639E-04 | 7.7273291E-05 |
| 8 | -4.1504 | 1.2209421E-03 | 3.7204363E-03 | 1.2333169E-05 | -5.997769E-05 | -1.7092366E-05 | 5.5820704E-06 | -1.1407915E-05 |
| 9 | -6.247 | -2.5453386E-03 | -1.1340166E-03 | -1.8154947E-04 | 2.2537805E-04 | 2.7874529E-05 | 7.8546738E-05 | 0 |
| 10 | -1 | -1.7684863E-03 | 2.40521E-04 | 9.3819857E-05 | 3.7850749E-06 | 1.6777153E-05 | 4.0132601E-05 | 0 |
| 11 | -1 | 2.2782649E-03 | -4.9600831E-05 | -1.4738933E-04 | -8.0460043E-05 | 2.958025E-05 | 8.0292021E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -3.6185825E-06 |
| 7 | -1.4400348E-05 |
| 8 | 7.7194179E-06 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.48 | mm | 0.0179 | printed | TABLE-US-00006 or the text next to it |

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
