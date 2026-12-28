# Zoom lens, 7 elements, 4.93 to 18.55 mm, f/3.5 to 6.99

- lens: US8587876B2/example-8
- source: US8587876B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.93 to 18.55
- f_number: 3.5 to 6.99
- half_field_deg: 44.38 to 12.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens having optical path bending member
and image pickup apparatus equipped with same". It has 7 elements and 8 aspheric surfaces. The focal
length is 4.93 to 18.55 mm at f/3.5 to 6.99, with a half field of 44.38 to 12.21 degrees. The table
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
| 1 | 4.93 | 3.5 | 44.375 | 11.82 | 1.61 | 3.03 |
| 2 | 10.45 | 5.95 | 21.45 | 4.17 | 13.08 | 1.65 |
| 3 | 18.55 | 6.99 | 12.205 | 0.4 | 24.07 | 0.42 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.831 | 0.95 | 1.5311 / 55.91 | element 1, asphere |
| 2 | 12.001 | 1.92 | air | asphere |
| 3 | infinity | 7 | 1.883 / 40.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | -287.847 | 1.51 | 1.63493 / 23.9 | element 2, asphere |
| 6 | -23.89 | d6 | air | asphere |
| 7 | infinity | 0.7 | air | stop |
| 8 | 6.094 | 2.45 | 1.58313 / 59.46 | element 3, asphere |
| 9 | -13.769 | 0.1 | air | asphere |
| 10 | 18.727 | 3.22 | 1.72 / 46.02 | element 4 |
| 11 | -11.693 | 0.52 | 1.8 / 29.84 | element 5 |
| 12 | 4.561 | d12 | air |  |
| 13 | 13.324 | 3.33 | 1.51633 / 64.06 | element 6 |
| 14 | -10.02 | d14 | air | asphere |
| 15 | -12.56 | 0.6 | 1.5311 / 55.91 | element 7, asphere |
| 16 | -12.973 | 0.35 | air |  |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.07313E-03 | -3.15508E-05 | 3.1668E-07 |
| 2 | 3.578 | 8.36072E-04 | 2.19679E-05 | -8.04809E-07 |
| 5 | 0 | -8.89903E-04 | 2.56386E-05 | 0 |
| 6 | 0 | -7.55491E-04 | 1.73458E-05 | 0 |
| 8 | 0 | -5.31694E-04 | -5.99689E-07 | 0 |
| 9 | 0 | 4.86196E-04 | 0 | 0 |
| 14 | 0 | 4.43386E-04 | -2.67304E-06 | 0 |
| 15 | 0 | -3.08363E-04 | 4.65425E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.93 | mm | 0.0197 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.375 deg, position 1 | 4.04 | mm | 0.0808 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 10.45 | mm | 0.0418 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.45 deg, position 2 | 4.04 | mm | 0.0808 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 18.55 | mm | 0.0742 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.205 deg, position 3 | 4.04 | mm | 0.0808 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
