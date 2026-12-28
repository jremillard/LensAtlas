# Zoom lens, 5 elements, 6.64 to 18.78 mm, f/4.14 to 6.45

- lens: US8917454B2/example-6
- source: US8917454B2
- example: Example 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.64 to 18.78
- f_number: 4.14 to 6.45
- half_field_deg: 33.23 to 12.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 6.64 to 18.78 mm at f/4.14 to 6.45, with a
half field of 33.23 to 12.07 degrees. The table gives 2 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 6.64 | 4.14 | 33.235 | 16.95 | 7.83 |
| 2 | 18.78 | 6.45 | 12.075 | 1.2 | 18.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.5754 | 1.5 | 1.59522 / 67.7 | element 1, asphere |
| 2 | 5.6 | 3.4 | air | asphere |
| 3 | 12.0756 | 1.8 | 1.63355 / 23.6 | element 2 |
| 4 | 15.1651 | d4 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 6.9088 | 1.91 | 1.59522 / 67.7 | element 3, asphere |
| 7 | -16.6941 | 0.6 | air |  |
| 8 | 47.4518 | 0.8 | 1.6727 / 32.1 | element 4, asphere |
| 9 | 5.6 | 0.5 | air | asphere |
| 10 | -30.0216 | 1.2 | 1.53389 / 56 | element 5 |
| 11 | -6.369 | d11 | air |  |
| 12 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 13 | infinity | 5.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.6715376 | 8.0379291E-04 | -1.1139418E-04 | 3.3636253E-04 | -1.4477662E-04 | 1.8157657E-05 | -7.2929086E-07 | 1.9179153E-07 |
| 2 | 0.1205322 | 1.2495915E-03 | -6.2813665E-06 | -3.9727116E-06 | 1.9475997E-04 | -9.5451205E-05 | 1.6819623E-06 | 3.4910952E-06 |
| 4 | -11.0000074 | -3.8608946E-04 | 3.7457055E-04 | -3.0572366E-04 | 1.5483197E-04 | -3.9129332E-05 | 2.0953145E-06 | 4.2839891E-07 |
| 6 | -10.5953668 | -3.927543E-04 | 3.9985179E-03 | -8.3523812E-04 | -3.0997757E-05 | -3.0620303E-05 | 1.6852626E-05 | 1.8499872E-06 |
| 8 | 0.8855545 | 2.0830315E-03 | -6.2895449E-03 | 2.6253374E-03 | -1.7611415E-04 | -1.1313965E-04 | -1.012508E-05 | 1.5842712E-05 |
| 9 | -6.5187848 | 1.9320204E-03 | -1.7425499E-03 | 1.9359943E-03 | -2.8515333E-04 | -5.3864927E-05 | -2.4601854E-06 | -7.1467259E-06 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 4.7720113E-09 | -1.0247021E-08 | 8.6053779E-10 |
| 2 | 2.2499427E-08 | -5.8293729E-08 | -3.1813511E-09 |
| 4 | -1.6590786E-08 | -6.6963293E-09 | 4.9722428E-10 |
| 6 | -1.5692237E-06 | 0 | 0 |
| 8 | -2.3763956E-07 | 0 | 0 |
| 9 | 5.6488227E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.64 | mm | 0.0266 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 18.78 | mm | 0.0751 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
