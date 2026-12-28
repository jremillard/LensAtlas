# Zoom lens, 8 elements, 18.54 to 34.91 mm, f/4.02 to 5.57

- lens: US8649107B2/embodiment-1
- source: US8649107B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.54 to 34.91
- f_number: 4.02 to 5.57
- half_field_deg: 40.11 to 21.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 8 elements
and 4 aspheric surfaces. The focal length is 18.54 to 34.91 mm at f/4.02 to 5.57, with a half field
of 40.11 to 21.77 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 18.54 | 4.02 | 40.11 | 16.948 | 4.073 | 3.02 |
| 2 | 26.99 | 4.82 | 27.78 | 7.167 | 4.275 | 8.677 |
| 3 | 34.91 | 5.57 | 21.77 | 2.2 | 4.503 | 13.783 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.813 | 1 | 1.883 / 40.8047 | element 1 |
| 2 | 13.862 | 0.1 | 1.517 / 49.9592 | element 2 |
| 3 | 12.769 | 4.004 | air | asphere |
| 4 | 16.57 | 1.611 | 1.92286 / 20.88 | element 3 |
| 5 | 24.778 | d5 | air |  |
| 6 | infinity | 0.6 | air | stop |
| 7 | 9.981 | 2.39 | 1.61881 / 63.8544 | element 4, asphere |
| 8 | -24.818 | 1.98 | air | asphere |
| 9 | 217.037 | 1.039 | 1.74077 / 27.76 | element 5 |
| 10 | 9.893 | 2.279 | air |  |
| 11 | -47.693 | 1.938 | 1.63854 / 55.4487 | element 6 |
| 12 | -10.545 | d12 | air |  |
| 13 | -17.478 | 1 | 1.75501 / 51.1567 | element 7, asphere |
| 14 | -173.166 | d14 | air |  |
| 15 | -21723.8 | 1.853 | 1.7552 / 27.53 | element 8 |
| 16 | -74.244 | 13.165 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.79419 | 3.81845E-05 | 2.99418E-07 | -2.30212E-09 | 1.63655E-11 |
| 7 | 0 | -9.79921E-05 | -5.69592E-07 | -1.2523E-08 | -4.32235E-10 |
| 8 | 0 | 1.77946E-04 | -1.87836E-06 | 3.9585E-08 | -1.20856E-09 |
| 13 | 0 | -3.32129E-05 | 4.01741E-07 | -1.21777E-08 | 2.32587E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.54 | mm | 0.0742 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 26.99 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 34.91 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
