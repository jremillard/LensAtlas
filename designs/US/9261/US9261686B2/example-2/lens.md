# Zoom lens, 10 elements, 28.81 to 72.7 mm, f/3.6 to 5.78

- lens: US9261686B2/example-2
- source: US9261686B2
- example: Example 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.81 to 72.7
- f_number: 3.6 to 5.78
- half_field_deg: 36.91 to 16.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 10
elements and 6 aspheric surfaces. The focal length is 28.81 to 72.7 mm at f/3.6 to 5.78, with a half
field of 36.91 to 16.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 28.81 | 3.6 | 36.91 | 33.894 | 2.998 | 4.942 |
| 2 | 43.48 | 4.3 | 26.45 | 15.164 | 7.352 | 9.318 |
| 3 | 72.7 | 5.78 | 16.57 | 1.2 | 13.848 | 21.194 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.2348 | 1.5 | 1.8348 / 42.72 | element 1 |
| 2 | 19.082 | 8.545 | air |  |
| 3 | -141.7044 | 1 | 1.8348 / 42.72 | element 2 |
| 4 | 85.0798 | 1.551 | air |  |
| 5 | 34.2084 | 2.378 | 1.9229 / 20.88 | element 3 |
| 6 | 60 | d6 | air |  |
| 7 | 23.7559 | 4.293 | 1.6935 / 53.2 | element 4, asphere |
| 8 | -51.0373 | 3 | air | asphere |
| 9 | infinity | 1.2 | air | stop |
| 10 | 121.7331 | 2.756 | 1.497 / 81.61 | element 5 |
| 11 | -22.2286 | 0.9 | 1.699 / 30.05 | element 6 |
| 12 | 25.2388 | 4.802 | air |  |
| 13 | -111.8307 | 1.938 | 1.6889 / 31.16 | element 7, asphere |
| 14 | -25.0042 | 1 | air | asphere |
| 15 | 44.8825 | 1.767 | 1.4875 / 70.44 | element 8 |
| 16 | 549.603 | d16 | air |  |
| 17 | -160.8511 | 0.8 | 1.8061 / 40.73 | element 9, asphere |
| 18 | 34.5945 | d18 | air | asphere |
| 19 | -53.5947 | 3.066 | 1.6034 / 38.01 | element 10 |
| 20 | -29.9041 | 29.17 | air |  |
| 21 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 22 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -5.91713E-06 | -3.45224E-08 | 7.51461E-11 |
| 8 | 0 | 1.35181E-05 | -5.03102E-08 | 1.58308E-10 |
| 13 | 0 | -1.93976E-05 | -2.15483E-07 | 9.58677E-11 |
| 14 | 0 | -2.07863E-05 | -1.63364E-07 | -2.7183E-10 |
| 17 | 0 | 5.48192E-06 | 8.29617E-09 | 9.30925E-11 |
| 18 | 0 | 2.0719E-05 | -6.21698E-08 | 1.69011E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.81 | mm | 0.115 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 43.48 | mm | 0.174 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 72.7 | mm | 0.291 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
