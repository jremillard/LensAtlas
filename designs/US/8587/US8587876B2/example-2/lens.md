# Zoom lens, 7 elements, 4.93 to 18.55 mm, f/3.5 to 6.99

- lens: US8587876B2/example-2
- source: US8587876B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.93 to 18.55
- f_number: 3.5 to 6.99
- half_field_deg: 40.73 to 12.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens having optical path bending member
and image pickup apparatus equipped with same". It has 7 elements and 8 aspheric surfaces. The focal
length is 4.93 to 18.55 mm at f/3.5 to 6.99, with a half field of 40.73 to 12.11 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.93 | 3.5 | 40.735 | 11.44 | 1.54 | 2.94 |
| 2 | 9.74 | 5.7 | 22.79 | 4.77 | 11.94 | 1.65 |
| 3 | 18.55 | 6.99 | 12.11 | 0.4 | 24.09 | 0.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.729 | 0.97 | 1.5311 / 55.91 | element 1, asphere |
| 2 | 12.902 | 1.85 | air | asphere |
| 3 | infinity | 7 | 1.883 / 40.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | -134.95 | 1.5 | 1.63493 / 23.9 | element 2, asphere |
| 6 | -22.715 | d6 | air | asphere |
| 7 | infinity | 0.7 | air | stop |
| 8 | 6.12 | 2.45 | 1.58313 / 59.46 | element 3, asphere |
| 9 | -14.173 | 0.1 | air | asphere |
| 10 | 17.067 | 3.22 | 1.6779 / 55.34 | element 4 |
| 11 | -17.947 | 0.52 | 1.8 / 29.84 | element 5 |
| 12 | 4.546 | d12 | air |  |
| 13 | 13.438 | 3.35 | 1.51633 / 64.06 | element 6 |
| 14 | -9.462 | d14 | air | asphere |
| 15 | -20 | 0.61 | 1.5311 / 55.91 | element 7, asphere |
| 16 | -20 | 0.35 | air |  |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.04598E-03 | -3.13038E-05 | 3.26785E-07 |
| 2 | 4.133 | 8.63342E-04 | 1.65689E-05 | -6.97112E-07 |
| 5 | 0 | -8.92289E-04 | 2.82135E-05 | 0 |
| 6 | 0 | -7.6204E-04 | 2.03867E-05 | 0 |
| 8 | 0 | -5.15115E-04 | 6.61255E-07 | 0 |
| 9 | 0 | 4.90565E-04 | 0 | 0 |
| 14 | 0 | 4.90118E-04 | -2.65331E-06 | 0 |
| 15 | 0 | -4.70846E-04 | 4.96149E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.93 | mm | 0.0197 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.735 deg, position 1 | 3.66 | mm | 0.0732 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.74 | mm | 0.039 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.79 deg, position 2 | 4.04 | mm | 0.0808 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 18.55 | mm | 0.0742 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.11 deg, position 3 | 4.04 | mm | 0.0808 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
