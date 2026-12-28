# Zoom lens, 5 elements, 10.56 to 39.8 mm, f/4.2 to 7.29

- lens: US9007697B2/example-3
- source: US9007697B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10.56 to 39.8
- f_number: 4.2 to 7.29
- half_field_deg: 31.92 to 8.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 5
elements and 8 aspheric surfaces. The focal length is 10.56 to 39.8 mm at f/4.2 to 7.29, with a half
field of 31.92 to 8.53 degrees. The table gives 2 positions.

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
| 1 | 10.56 | 4.2 | 31.92 | 38.22 | 4.54 |
| 2 | 39.8 | 7.29 | 8.53 | 0.83 | 32.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -254.1493 | 2.34 | 1.53389 / 56 | element 1, asphere |
| 2 | 10.3588 | 5.14 | air | asphere |
| 3 | 19.0564 | 2.8 | 1.648 / 20 | element 2 |
| 4 | 26.6475 | d4 | air | asphere |
| 5 | infinity | 2.03 | air | stop |
| 6 | 11.0135 | 4.15 | 1.64 / 47 | element 3, asphere |
| 7 | -27.3956 | 0.23 | air |  |
| 8 | -24.6348 | 2.34 | 1.63355 / 23.6 | element 4, asphere |
| 9 | 24.9496 | 4.67 | air | asphere |
| 10 | -18.8495 | 2.02 | 1.53389 / 56 | element 5, asphere |
| 11 | -12.5406 | d11 | air | asphere |
| 12 | infinity | 1.25 | 1.5168 / 64.2 |  |
| 13 | infinity | 16.95 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.5734894 | 1.0032316E-03 | -8.1057546E-05 | 2.504268E-05 | 2.9921605E-06 | -1.1149005E-06 | -7.2929416E-08 | 2.0758191E-08 |
| 2 | 0.1005323 | 3.3994625E-04 | 4.859952E-04 | -1.6109963E-04 | 4.4035348E-05 | -5.1375038E-06 | -1.0636232E-07 | 2.4173644E-08 |
| 4 | -1.3047225 | 2.6383815E-04 | -3.3692057E-04 | 1.0014716E-04 | -1.4124732E-05 | -1.1167345E-07 | 1.7826466E-07 | -1.2396842E-09 |
| 6 | -6.728298 | -1.8371353E-04 | 9.0704795E-04 | -1.9611979E-04 | 3.0493914E-05 | 2.2797495E-06 | -4.1298096E-07 | -3.2870401E-07 |
| 8 | -0.8995791 | 1.8866142E-04 | 1.018596E-04 | 1.7580256E-04 | -4.5821573E-05 | -9.2026036E-06 | 7.2496582E-07 | 1.0776877E-06 |
| 9 | -1.9433058 | 2.0665075E-05 | 6.4123511E-04 | 7.7402734E-05 | -5.2740251E-05 | -2.6103119E-06 | 1.0486835E-06 | 5.5087211E-07 |
| 10 | -2.9563947 | 7.9279449E-04 | -2.5537471E-04 | -5.8357584E-07 | -2.2595077E-06 | -1.8902953E-06 | -3.6905622E-07 | -5.372233E-08 |
| 11 | -3.5460405 | 8.1883206E-04 | -4.4408336E-04 | 1.8249801E-05 | -1.063501E-06 | -1.5948402E-06 | -1.3723835E-07 | 4.0858764E-08 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 4.7212173E-10 | -2.0159843E-10 | 7.855644E-12 |
| 2 | 1.3201382E-09 | 2.3962978E-10 | -3.5327902E-11 |
| 4 | -8.0134068E-10 | -1.497479E-10 | 1.471172E-11 |
| 6 | 5.1216116E-08 | 0 | 0 |
| 8 | -1.4825265E-07 | 0 | 0 |
| 9 | -5.3392266E-08 | 0 | 0 |
| 10 | 8.755695E-08 | 0 | 0 |
| 11 | 2.7676528E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.56 | mm | 0.0422 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 39.8 | mm | 0.159 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
