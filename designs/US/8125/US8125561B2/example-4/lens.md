# Zoom lens, 10 elements, 4.424 to 20.2 mm, f/3.38 to 5.4

- lens: US8125561B2/example-4
- source: US8125561B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.424 to 20.2
- f_number: 3.38 to 5.4
- half_field_deg: 36.42 to 7.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zooming optical system and electronic image
pickup apparatus using the same". It has 10 elements and 12 aspheric surfaces. The focal length is
4.424 to 20.2 mm at f/3.38 to 5.4, with a half field of 36.42 to 7.79 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 | d14 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.42436 | 3.3781 | 36.425 | 0.26805 | 5.30251 | 3.56505 | 3.33728 | 0.82216 |
| 2 | 9.46005 | 4.5537 | 16.515 | 2.74497 | 2.83158 | 1.60785 | 3.73709 | 2.36919 |
| 3 | 20.20005 | 5.4014 | 7.795 | 5.43426 | 0.12963 | 0.5 | 3.41463 | 3.82216 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 87.1574 | 0.6 | 1.82918 / 24.06 | element 1 |
| 3 | 8.7187 | 1.275 | air | asphere |
| 4 | infinity | 6.1 | 1.91048 / 31.32 |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 8.1672 | 1.7719 | 1.59412 / 67.02 | element 2, asphere |
| 7 | -9.4161 | d7 | air | asphere |
| 8 | -7.8115 | 0.6 | 1.68082 / 55.34 | element 3, asphere |
| 9 | 2.6513 | 0.2807 | air | asphere |
| 10 | 3.4523 | 0.9209 | 1.63895 / 23.27 | element 4, asphere |
| 11 | 9.7438 | d11 | air | asphere |
| 12 | 10.6592 | 0.6415 | 1.53296 / 55.69 | element 5, asphere |
| 13 | infinity | 0.2 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 2.9479 | 2.0144 | 1.53296 / 55.69 | element 6, asphere |
| 16 | -17.6503 | 0.05 | air | asphere |
| 17 | 15.3556 | 0.8748 | 1.49846 / 81.54 | element 7 |
| 18 | -8.1724 | 0.5 | 1.82918 / 24.06 | element 8 |
| 19 | 7.3367 | d19 | air | asphere |
| 20 | -4.0377 | 0.5 | 1.83945 / 42.71 | element 9 |
| 21 | -33.8712 | d21 | air |  |
| 22 | -363.2748 | 1.8703 | 1.53296 / 55.69 | element 10 |
| 23 | -3.2499 | 0 | air | asphere |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 0.3 | 1.51825 / 64.14 |  |
| 26 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.8436 | 4.9876E-04 | -6.8388E-06 | 0 | 0 |
| 6 | -1.0399 | 2.7188E-04 | -5.6584E-06 | 0 | 0 |
| 7 | -1.0078 | 4.6631E-04 | -6.3127E-06 | 0 | 0 |
| 8 | 5 | -1.8561E-03 | 4.5206E-04 | 0 | 0 |
| 9 | -2.2813 | 4.2704E-03 | -6.6223E-04 | 0 | 0 |
| 10 | -4.0597 | 9.816E-03 | -2.4322E-04 | 0 | 0 |
| 11 | -2.5434 | -2.4515E-04 | 1.0771E-03 | 0 | 0 |
| 12 | 3.7311 | -7.4039E-04 | -1.2066E-05 | 0 | 0 |
| 15 | -0.6847 | 2.2304E-03 | 1.4534E-04 | 0 | 0 |
| 16 | 1.6474 | -2.0384E-03 | 1.1739E-04 | 0 | 0 |
| 19 | 4.6611 | 1.0319E-02 | 1.0557E-03 | 7.9981E-05 | 1.0618E-04 |
| 23 | -4.3505 | -2.4066E-03 | 4.4175E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.42436 | mm | 0.0177 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.7948 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.425 deg, position 1 | 2.9 | mm | 0.058 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 9.46005 | mm | 0.0378 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.7948 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 20.20005 | mm | 0.0808 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.7948 | mm | 0.0101 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_2` (calculated 0.786068): one BF (0.7948) printed for all positions; the
  table gives 0.786.
- **Doubtful value** `bf_3` (calculated 0.781953): one BF printed for all positions; the table gives
  0.782.
- Index: the patent says that the index is at the d line, but 8 of the 9 materials are known glasses
  or plastics that have this index at the e line (546.1 nm), and 1 fits the d line. For example,
  1.49846 is the glass or plastic with 1.49700 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
