# Wide-angle lens, 4 elements, 0.95 mm, f/2.04

- lens: US11237362B2/embodiment-8
- source: US11237362B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.95
- f_number: 2.04
- half_field_deg: 51
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 0.95 mm at f/2.04, with a half field of 51
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.415 | 0.25 | 1.545 / 56.1 | element 1, asphere |
| 2 | 2.433 | 0.186 | air | asphere |
| 3 | infinity | 0.113 | air | stop |
| 4 | -3.532 | 0.779 | 1.544 / 56 | element 2, asphere |
| 5 | -0.924 | -0.174 | air | asphere |
| 6 | infinity | 0.204 | air |  |
| 7 | 1.359 | 0.95 | 1.544 / 56 | element 3, asphere |
| 8 | -0.518 | 0.07 | air | asphere |
| 9 | -0.363 | 0.483 | 1.669 / 19.4 | element 4, asphere |
| 10 | -0.728 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.357 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -57.248 | 1.5088E+00 | -2.6722E+00 | 2.4024E+00 | 5.9163E+00 | -9.986E+00 | 0 | 0 |
| 2 | 0 | 2.8247E+00 | 1.9419E+02 | -8.3208E+03 | 1.875E+05 | -2.3932E+06 | 1.7304E+07 | -6.4545E+07 |
| 4 | 0 | 4.4956E-01 | 1.2842E+01 | -1.0549E+02 | 2.7282E+02 | 0 | 0 | 0 |
| 5 | 0 | -2.852E-01 | 6.614E-01 | 8.9218E+00 | -3.9368E+01 | 5.6575E+01 | -2.5756E+01 | 0 |
| 7 | -12.587 | -2.6687E-02 | 3.1015E+00 | -2.2934E+01 | 1.0063E+02 | -2.6135E+02 | 3.78E+02 | -2.7555E+02 |
| 8 | -3.4013 | -8.511E-01 | -1.3524E+00 | 3.1512E+01 | -1.629E+02 | 4.9335E+02 | -9.5223E+02 | 1.1207E+03 |
| 9 | -2.3332 | -9.0789E-01 | 5.7263E+00 | -1.3653E+01 | 2.0152E+01 | -2.8182E+01 | 2.6936E+01 | 1.1454E+01 |
| 10 | -0.83336 | 9.85E-01 | -2.0304E+00 | 1.6233E+01 | -6.6421E+01 | 1.5441E+02 | -2.1849E+02 | 1.8516E+02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 9.4617E+07 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 7.5661E+01 | 0 |
| 8 | -7.1675E+02 | 1.8836E+02 |
| 9 | -4.1903E+01 | 2.075E+01 |
| 10 | -8.5441E+01 | 1.6239E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.95 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.61 | mm | 0.0129 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.08 | mm | 0.0166 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.84 | mm | 0.00672 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.31 | mm | 0.0185 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
