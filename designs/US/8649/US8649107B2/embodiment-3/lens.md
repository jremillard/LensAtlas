# Zoom lens, 7 elements, 18.53 to 34.9 mm, f/4.09 to 5.78

- lens: US8649107B2/embodiment-3
- source: US8649107B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.53 to 34.9
- f_number: 4.09 to 5.78
- half_field_deg: 38.68 to 21.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 7 elements
and 5 aspheric surfaces. The focal length is 18.53 to 34.9 mm at f/4.09 to 5.78, with a half field
of 38.68 to 21.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 18.53 | 4.09 | 38.68 | 17.007 | 7.782 | 0.785 |
| 2 | 24.98 | 4.76 | 29.09 | 8.911 | 7.942 | 5.278 |
| 3 | 34.9 | 5.78 | 21.36 | 2.2 | 8.188 | 12.007 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.716 | 1 | 1.85135 / 40.1038 | element 1, asphere |
| 2 | 12.5 | 4.445 | air | asphere |
| 3 | 15.178 | 1.413 | 2.0027 / 19.3166 | element 2 |
| 4 | 18.853 | d4 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | 11.893 | 1.262 | 1.61881 / 63.8544 | element 3, asphere |
| 7 | 37.196 | 2.687 | air | asphere |
| 8 | 75.299 | 2.42 | 1.83481 / 42.72 | element 4 |
| 9 | -8.298 | 1.4 | 1.7552 / 27.53 | element 5 |
| 10 | -65.98 | d10 | air |  |
| 11 | -13.5 | 0.7 | 1.6968 / 55.4588 | element 6, asphere |
| 12 | -173.166 | d12 | air |  |
| 13 | -21723.8 | 3 | 1.7433 / 49.2208 | element 7 |
| 14 | -36.836 | 12.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.48453E-05 | 3.61208E-07 | -1.8406E-09 | 3.38051E-12 |
| 2 | -0.79419 | 5.91181E-06 | 4.57702E-07 | 4.80698E-10 | -6.12636E-12 |
| 6 | 0 | 7.73077E-06 | -6.05649E-06 | 3.39452E-07 | -9.58423E-09 |
| 7 | 0 | 9.41928E-05 | -7.03857E-06 | 4.56416E-07 | -1.2778E-08 |
| 11 | 0 | -2.13388E-04 | -1.70146E-06 | -2.08982E-08 | -8.01664E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.53 | mm | 0.0741 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 24.98 | mm | 0.0999 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 34.9 | mm | 0.14 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
