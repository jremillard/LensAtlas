# Zoom lens, 8 elements, 4.8 to 23.06 mm, f/3.4 to 6

- lens: US8432623B2/example-4
- source: US8432623B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 23.06
- f_number: 3.4 to 6
- half_field_deg: 43.65 to 9.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus using the
same". It has 8 elements and 9 aspheric surfaces. The focal length is 4.8 to 23.06 mm at f/3.4 to 6,
with a half field of 43.65 to 9.14 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.8 | 3.4 | 43.65 | 15.1 | 1.83 | 2.44 |
| 2 | 10.5 | 5.41 | 20.045 | 4.94 | 7.2 | 2.51 |
| 3 | 23.06 | 6 | 9.14 | 0.15 | 19.11 | 3.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.477 | 0.85 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.176 | 1.3 | air | asphere |
| 3 | 10.359 | 1.8 | 2.0018 / 19.3 | element 2 |
| 4 | 29.108 | d4 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | 4.947 | 1.5 | 1.85135 / 40.1 | element 3, asphere |
| 7 | 21.566 | 0.8 | 1.902 / 25.1 | element 4 |
| 8 | 6.291 | 0.3 | air | asphere |
| 9 | 6.686 | 1.46 | 2.00069 / 25.46 | element 5 |
| 10 | 4.056 | 1.7 | 1.497 / 81.54 | element 6 |
| 11 | -23.182 | 0.5 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | -100 | 3.02 | 1.8044 / 39.59 | element 7, asphere |
| 14 | -14.045 | d14 | air | asphere |
| 15 | -9.8 | 0.85 | 1.497 / 81.61 | element 8, asphere |
| 16 | -69.166 | 0.1 | air | asphere |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.26556E-04 | -2.18462E-06 | 3.61581E-11 | 0 |
| 2 | -1.303 | 3.96923E-04 | 7.35544E-06 | -2.18655E-07 | 0 |
| 6 | 0 | -8.6462E-05 | 3.83219E-05 | 8.35946E-07 | 0 |
| 8 | 0 | 7.98456E-04 | 1.48016E-04 | 5.27245E-06 | 0 |
| 11 | 0 | 1.38587E-03 | -2.08311E-04 | 3.36686E-05 | 0 |
| 13 | 0 | 8.52767E-05 | 2.2773E-07 | 2.01575E-07 | -8.87672E-09 |
| 14 | 0 | 1.5E-04 | -3E-06 | 0 | 0 |
| 15 | 0 | -5.55867E-04 | -5.89059E-05 | 1.54365E-06 | 0 |
| 16 | 0 | 1.85833E-04 | -1.66266E-04 | 1.12858E-05 | -2.90326E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.63 | mm | 0.00652 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.65 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.63 | mm | 0.00652 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 23.06 | mm | 0.0922 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.63 | mm | 0.0115 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
- Surface 5 is a flare stop; the aperture stop is surface 12.
- **Doubtful value** `bf_1` (calculated 1.61491): the patent means something else, or the number is
  misprinted.
- **Doubtful value** `bf_2` (calculated 1.61822): printed BF 1.63 equals the table's spaces behind
  the last lens in air; the paraxial focus is 1.618.
- **Doubtful value** `bf_3` (calculated 1.60227): printed BF 1.63 equals the table's spaces behind
  the last lens in air; the paraxial focus is 1.602.
