# Zoom lens, 13 elements, 3.88 to 56.99 mm, f/1.62 to 2.85

- lens: US10502937B2/example-20
- source: US10502937B2
- example: Example 20, TABLE-US-00031 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.88 to 56.99
- f_number: 1.62 to 2.85
- half_field_deg: 44.39 to 3.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 13 elements and 8 aspheric surfaces. The focal length is
3.88 to 56.99 mm at f/1.62 to 2.85, with a half field of 44.39 to 3.52 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.88 | 1.62 | 44.39 | 0.6 | 41.43 | 11.89 | 2.14 | 7.9 |
| 2 | 14.87 | 2.5 | 13.08 | 23.23 | 18.8 | 1.29 | 7.03 | 13.61 |
| 3 | 56.99 | 2.85 | 3.515 | 40.76 | 1.27 | 1.2 | 13.97 | 6.76 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.809 | 1.6 | 1.85478 / 24.8 | element 1 |
| 2 | 38.766 | 7.95 | 1.55032 / 75.5 | element 2 |
| 3 | 223.53 | 0.25 | air |  |
| 4 | 42.992 | 4.85 | 1.7725 / 49.6 | element 3 |
| 5 | 124.311 | d5 | air |  |
| 6 | 111.728 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 9.925 | 6.5 | air |  |
| 8 | -20.833 | 0.8 | 1.8208 / 42.71 | element 5, asphere |
| 9 | 21.858 | 3.65 | air | asphere |
| 10 | 53.779 | 4.5 | 1.85478 / 24.8 | element 6 |
| 11 | -46.798 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 19.827 | 5.19 | 1.80625 / 40.91 | element 7, asphere |
| 14 | -131.067 | 2.97 | air | asphere |
| 15 | 20.975 | 0.93 | 1.92119 / 23.96 | element 8 |
| 16 | 10.285 | 4.75 | 1.43875 / 94.66 | element 9 |
| 17 | -27.23 | d17 | air |  |
| 18 | -25.524 | 1 | 1.53071 / 55.69 | element 10, asphere |
| 19 | 13.782 | d19 | air | asphere |
| 20 | 16.275 | 5 | 1.53071 / 55.69 | element 11, asphere |
| 21 | -27.265 | 1.72 | air | asphere |
| 22 | 20.023 | 1 | 1.85478 / 24.8 | element 12 |
| 23 | 7.838 | 4.62 | 1.6516 / 58.55 | element 13 |
| 24 | -64.137 | 1.9 | air |  |
| 25 | infinity | 1.66 | 1.51633 / 64.14 |  |
| 26 | infinity | 1.1 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 2.99006E-04 | -6.80181E-06 | 7.46586E-08 | -3.35157E-10 |
| 9 | 0 | 2.04324E-04 | -7.27771E-06 | 8.67538E-08 | -4.05303E-10 |
| 13 | 0 | -4.49296E-06 | 6.46834E-08 | 0 | 0 |
| 14 | 0 | 2.87299E-05 | 4.39112E-08 | 0 | 0 |
| 18 | 0 | -4.90342E-05 | 1.74426E-07 | 0 | 0 |
| 19 | 0 | -1.16616E-04 | -7.34683E-07 | 0 | 0 |
| 20 | 0 | 7.27663E-06 | -4.33891E-07 | 0 | 0 |
| 21 | 0 | 1.07199E-04 | -5.82775E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.88 | mm | 0.0155 | printed | TABLE-US-00031 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.39 deg, position 1 | 3.57 | mm | 0.0714 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 14.87 | mm | 0.0595 | printed | TABLE-US-00031 or the text next to it |
| f_3 | focal length | position 3 | 56.99 | mm | 0.228 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
