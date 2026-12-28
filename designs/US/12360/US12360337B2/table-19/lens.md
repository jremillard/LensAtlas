# Telephoto lens, 5 elements, 19.89 mm, f/4.18

- lens: US12360337B2/table-19
- source: US12360337B2
- example: Table 19, TABLE-US-00019 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.89
- f_number: 4.18
- half_field_deg: 10.61
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by BEIJING XIAOMI MOBILE SOFTWARE CO., LTD. from the patent "Optical imaging module
and device and electronic device". It has 5 elements and 8 aspheric surfaces. The focal length is
19.89 mm at f/4.18, with a half field of 10.61 degrees.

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
- Half field: 10.61 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.9438 | 2.74 | 1.543 / 56.1 | element 1, asphere |
| 2 | -24.5287 | 0.1 | air | asphere |
| 3 | 8.4967 | 0.96 | 1.629 / 23.3 | element 2, asphere |
| 4 | 3.0696 | 0.48 | air | asphere |
| 5 | infinity | 0.27 | air | stop in the patent, stop |
| 6 | -6.5485 | 1.12 | 1.654 / 21.3 | element 3, asphere |
| 7 | -5.396 | 0.11 | air |  |
| 8 | 54.5302 | 0.95 | 1.522 / 48.4 | element 4, asphere |
| 9 | 15.6395 | 1.1 | air | asphere |
| 10 | 13.0528 | 0.8 | 1.674 / 19 | element 5, asphere |
| 11 | 13.5018 | 8.57 | air |  |
| 12 | infinity | 0.21 | 1.516 / 64.17 |  |
| 13 | infinity | 1.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.726959 | -2.97968E-04 | -2.57643E-05 | 1.99468E-06 | -4.8512E-07 | 2.70247E-08 | 0 |
| 2 | 0 | 2.3705E-03 | -1.2848E-04 | -6.19635E-06 | 5.18614E-06 | -5.65383E-07 | 4.57167E-08 |
| 3 | -19.8449 | -3.83414E-03 | -8.60239E-05 | 1.9066E-05 | 9.01807E-07 | 1.30677E-07 | 0 |
| 4 | -3.54294 | 2.2751E-03 | -6.38411E-04 | 1.22916E-04 | -5.63116E-06 | -7.9638E-07 | 2.11335E-07 |
| 6 | 0 | -6.7793E-05 | -9.67318E-05 | 0 | 0 | 0 | 0 |
| 8 | 0 | 2.72577E-03 | 1.92913E-05 | -8.20973E-05 | 3.18603E-05 | -6.15073E-06 | 4.58166E-07 |
| 9 | 0 | 4.60576E-03 | -3.75279E-05 | -3.14166E-05 | 1.26244E-05 | -1.87565E-06 | 0 |
| 10 | 0 | 1.18277E-03 | -7.05315E-06 | 2.00116E-06 | -2.23949E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.89 | mm | 0.0796 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent. Something stays unclear, see below.
- Surfaces 7 and 11 are marked aspheric in Table 19, but Table 20 gives no coefficients for them;
  they are shown as spheres.
