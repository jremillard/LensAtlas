# Zoom lens, 8 elements, 18.52 to 34.9 mm, f/4.09 to 6.01

- lens: US8649107B2/embodiment-2
- source: US8649107B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.52 to 34.9
- f_number: 4.09 to 6.01
- half_field_deg: 38.84 to 21.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 8 elements
and 4 aspheric surfaces. The focal length is 18.52 to 34.9 mm at f/4.09 to 6.01, with a half field
of 38.84 to 21.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 6 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 18.52 | 4.09 | 38.84 | 16.539 | 7.367 | 0.979 |
| 2 | 24.97 | 4.86 | 29.11 | 8.792 | 7.482 | 5.698 |
| 3 | 34.9 | 6.01 | 21.36 | 2.2 | 7.747 | 12.483 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.607 | 1 | 1.883 / 40.8047 | element 1 |
| 2 | 15.545 | 0.1 | 1.517 / 49.9592 | element 2 |
| 3 | 14.244 | 4.497 | air | asphere |
| 4 | 20.035 | 1.517 | 1.92286 / 20.88 | element 3 |
| 5 | 30.793 | d5 | air |  |
| 6 | infinity | 0.6 | air | stop |
| 7 | 10.928 | 3 | 1.61881 / 63.8544 | element 4, asphere |
| 8 | 104.292 | 0.5 | air | asphere |
| 9 | -118.496 | 2.8 | 1.83481 / 42.72 | element 5 |
| 10 | -8.923 | 1.4 | 1.74077 / 27.76 | element 6 |
| 11 | -55.095 | d11 | air |  |
| 12 | -13.5 | 1.2 | 1.744 / 44.7192 | element 7, asphere |
| 13 | -173.166 | d13 | air |  |
| 14 | -21723.8 | 3 | 1.7433 / 49.2208 | element 8 |
| 15 | -36.816 | 12.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.79419 | 2.68223E-05 | 2.16021E-07 | -1.50337E-09 | 9.60158E-12 |
| 7 | 0 | -1.71698E-05 | -5.56617E-07 | -1.57147E-09 | 1.09108E-10 |
| 8 | 0 | 8.64552E-05 | -1.24727E-06 | 7.75912E-08 | -1.70809E-09 |
| 12 | 0 | -2.46673E-04 | -3.20591E-06 | -4.83094E-09 | -2.21635E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.52 | mm | 0.0741 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 24.97 | mm | 0.0999 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 34.9 | mm | 0.14 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
