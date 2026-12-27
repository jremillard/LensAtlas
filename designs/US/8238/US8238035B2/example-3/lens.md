# Zoom lens, 15 elements, 14.3 to 146.9 mm, f/4.08 to 5.77

- lens: US8238035B2/example-3
- source: US8238035B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.3 to 146.9
- f_number: 4.08 to 5.77
- half_field_deg: 39.8 to 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 15 elements and 6 aspheric surfaces. The focal length is 14.3 to 146.9 mm at
f/4.08 to 5.77, with a half field of 39.8 to 4.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d16 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.3 | 4.08 | 39.8 | 0.516 | 1.963 | 13.677 | 6.224 | 5.716 | 11.903 |
| 2 | 45.9 | 5.4 | 13.7 | 25.224 | 2.863 | 7.457 | 1.269 | 2.403 | 29.995 |
| 3 | 146.9 | 5.77 | 4.4 | 47.998 | 6.211 | 1.312 | 0.806 | 1.187 | 43.288 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.516 | 2.1 | 1.85026 / 32.27 | element 1 |
| 2 | 48.916 | 0.2 | air |  |
| 3 | 48.393 | 7.407 | 1.497 / 81.54 | element 2 |
| 4 | -396.98 | 0.15 | air |  |
| 5 | 44.354 | 4.563 | 1.497 / 81.54 | element 3 |
| 6 | 124.506 | d6 | air |  |
| 7 | 126.154 | 1.2 | 1.80476 / 40.87 | element 4, asphere |
| 8 | 12.367 | 5.11 | air | asphere |
| 9 | -26.275 | 0.9 | 1.83481 / 42.71 | element 5 |
| 10 | 1342.002 | 0.15 | air |  |
| 11 | 27.248 | 3.569 | 1.80518 / 25.42 | element 6 |
| 12 | -33.488 | d12 | air |  |
| 13 | -16.594 | 0.9 | 1.788 / 47.37 | element 7 |
| 14 | 32.583 | 1.908 | 1.7552 / 27.51 | element 8 |
| 15 | -119.383 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 18.595 | 4.521 | 1.58313 / 59.38 | element 9, asphere |
| 18 | -76.713 | 0.15 | air | asphere |
| 19 | 18.614 | 3.194 | 1.618 / 63.33 | element 10 |
| 20 | -650.182 | 0.9 | 1.90366 / 31.32 | element 11 |
| 21 | 17.356 | d21 | air |  |
| 22 | 17.671 | 8.23 | 1.4965 / 81.53 | element 12, asphere |
| 23 | -19.3 | 5.169 | air | asphere |
| 24 | -20.763 | 2.334 | 1.58144 / 40.75 | element 13 |
| 25 | -13.525 | 1.2 | 1.883 / 40.76 | element 14 |
| 26 | 49.761 | 3.135 | 1.68893 / 31.07 | element 15 |
| 27 | -39.408 | d27 | air |  |
| 28 | infinity | 4.082 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 18.1311 | 3.2422E-05 | -4.0541E-07 | 3.7525E-09 | -1.7137E-11 | 3.2072E-14 |
| 8 | 0.204 | 9.2398E-06 | -5.4202E-07 | 0 | -3.5394E-11 | 0 |
| 17 | -0.5447 | -1.539E-05 | 9.4736E-08 | 2.8325E-10 | -3.1053E-11 | 0 |
| 18 | -27.1957 | -9.3004E-07 | 2.7346E-07 | -4.2851E-09 | 5.8264E-11 | -7.3895E-13 |
| 22 | 0.2126 | -1.1506E-05 | 4.9249E-07 | 8.127E-10 | 2.7368E-11 | 0 |
| 23 | -0.7278 | 5.6357E-05 | 5.9386E-07 | -3.6693E-09 | 1.5914E-10 | -3.7147E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.3 | mm | 0.0572 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.8 deg, position 1 | 10.64 | mm | 0.213 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 45.9 | mm | 0.184 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 146.9 | mm | 0.588 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 11.0759). The patent means something else, or the number was misread.
