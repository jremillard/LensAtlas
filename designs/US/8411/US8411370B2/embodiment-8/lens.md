# Zoom lens, 12 elements, 4.8 to 85.49 mm, f/3.41 to 5.89

- lens: US8411370B2/embodiment-8
- source: US8411370B2
- example: Embodiment 8, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 85.49
- f_number: 3.41 to 5.89
- half_field_deg: 40.69 to 2.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and 7 aspheric surfaces. The focal length is 4.8 to 85.49 mm at f/3.41 to 5.89, with a half
field of 40.69 to 2.56 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 3.41 | 40.69 | 0.35 | 18.462 | 6.348 | 4.628 |
| 2 | 21.25 | 4.69 | 10.25 | 14.963 | 5.192 | 4.597 | 13.68 |
| 3 | 85.49 | 5.89 | 2.56 | 25.412 | 0.45 | 21.301 | 4.276 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.316 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 28.839 | 4.548 | 1.497 / 81.608 | element 2 |
| 3 | -589.717 | 0.15 | air |  |
| 4 | 26.219 | 3.078 | 1.72916 / 54.674 | element 3 |
| 5 | 78.875 | d5 | air |  |
| 6 | 240.717 | 0.3 | 1.8208 / 42.706 | element 4, asphere |
| 7 | 6.259 | 3.049 | air | asphere |
| 8 | -18.546 | 0.45 | 1.755 / 52.323 | element 5 |
| 9 | 10.807 | 0.25 | air |  |
| 10 | 8.161 | 1.863 | 1.92286 / 20.88 | element 6, asphere |
| 11 | 32.888 | d11 | air | asphere |
| 12 | infinity | 0 | air | stop in the patent, stop |
| 13 | 6.044 | 1.602 | 1.497 / 81.608 | element 7 |
| 14 | 1247.358 | 1.654 | air |  |
| 15 | 11.056 | 1.648 | 1.75501 / 51.158 | element 8, asphere |
| 16 | -12.969 | 0.45 | 1.8061 / 33.269 | element 9 |
| 17 | 7.988 | 0.513 | air |  |
| 18 | -30 | 1 | 1.4971 / 81.56 | element 10 |
| 19 | -12.834 | d19 | air | asphere |
| 20 | 15.233 | 1.644 | 1.72903 / 54.041 | element 11, asphere |
| 21 | -200 | 0.4 | 1.90366 / 31.315 | element 12 |
| 22 | 51.627 | d22 | air |  |
| 23 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 24 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.94611E-04 | -1.32866E-05 | 1.36679E-07 | -5.05058E-10 |
| 7 | 0 | 2.20409E-04 | 3.96332E-06 | 2.65125E-07 | -1.43295E-08 |
| 10 | -2.55737 | -1.28612E-04 | 8.49045E-06 | -2.36611E-07 | 0 |
| 11 | 0 | -3.02933E-04 | 2.38943E-06 | -1.36738E-07 | -1.98531E-11 |
| 15 | 0 | -6.78911E-04 | -6.74477E-06 | -1.31726E-06 | 0 |
| 19 | 0 | -1.64076E-05 | 4.08668E-05 | -3.09774E-06 | 0 |
| 20 | 0 | -1.25963E-05 | 2.04565E-06 | -1.06412E-07 | 2.25025E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 21.25 | mm | 0.085 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 85.49 | mm | 0.342 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
