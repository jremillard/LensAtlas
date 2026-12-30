# Zoom lens, 14 elements, 16.48 to 33.95 mm, f/4.1 to 4.09

- lens: US9817218B2/embodiment-2
- source: US9817218B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.95
- f_number: 4.1 to 4.09
- half_field_deg: 54.19 to 31.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SONY CORPORATION from the patent "Zoom lens and imaging apparatus". It has 14
elements and 8 aspheric surfaces. The focal length is 16.48 to 33.95 mm at f/4.1 to 4.09, with a
half field of 54.19 to 31.84 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d15 | d17 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 4.1 | 54.19 | 35.925 | 5.404 | 2.312 | 24.289 |
| 2 | 24 | 4.09 | 41.71 | 16.297 | 5.416 | 2.3 | 32.19 |
| 3 | 33.95 | 4.09 | 31.84 | 3.307 | 4.865 | 2.851 | 41.848 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1500 | 2.8 | 1.77173 / 49.2 | element 1, asphere |
| 2 | 23.051 | 7.296 | air | asphere |
| 3 | 53.179 | 1.8 | 1.83945 / 42.7 | element 2 |
| 4 | 25.233 | 0.15 | 1.53699 / 41.7 | element 3 |
| 5 | 27.823 | 9.839 | air | asphere |
| 6 | -55.866 | 1.7 | 1.80831 / 46.5 | element 4 |
| 7 | -195.709 | 0.5 | air |  |
| 8 | 70.182 | 3.977 | 2.00912 / 29.1 | element 5 |
| 9 | -168.913 | d9 | air |  |
| 10 | -134.85 | 1.764 | 1.57124 / 56 | element 6 |
| 11 | -49.618 | 0.9 | air |  |
| 12 | infinity | 0.8 | air | stop |
| 13 | 25.397 | 2.659 | 1.74688 / 49.3 | element 7, asphere |
| 14 | 14.66 | 5.274 | 1.49845 / 81.5 | element 8 |
| 15 | 157.123 | d15 | air |  |
| 16 | 42.875 | 3.5 | 1.48914 / 70.3 | element 9, asphere |
| 17 | -55.819 | d17 | air | asphere |
| 18 | 219.2 | 0.9 | 1.80831 / 46.5 | element 10 |
| 19 | 16.702 | 2.376 | 1.49845 / 81.6 | element 11 |
| 20 | 26.643 | 0.85 | air |  |
| 21 | 20.442 | 6.088 | 1.49845 / 81.6 | element 12 |
| 22 | -27.471 | 1.694 | air |  |
| 23 | 119.522 | 2.6 | 1.43809 / 95 | element 13 |
| 24 | -68.702 | 2.193 | air |  |
| 25 | -46.491 | 1.4 | 1.77767 / 47.1 | element 14, asphere |
| 26 | 41.49 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | 1.7847E-05 | -2.7556E-08 | 2.7793E-11 | -1.6945E-14 | 4.51E-18 |
| 2 | -0.6398 | 1.0302E-05 | 3.0287E-08 | -5.1404E-11 | 2.4512E-14 | 0 |
| 5 | -0.8831 | 1.9716E-05 | -7.7329E-09 | -4.4147E-11 | 2.7278E-13 | -4.1308E-16 |
| 13 | 0 | -9.0247E-06 | -2.5995E-08 | 1.509E-10 | -7.7954E-13 | 0 |
| 16 | 0 | 1.5069E-05 | -9.179E-08 | 1.4508E-09 | -1.7008E-11 | 0 |
| 17 | 0 | 2.978E-06 | -1.4257E-07 | 1.413E-09 | -1.6252E-11 | 0 |
| 25 | 0 | -2.0173E-05 | -3.2261E-07 | 1.2161E-09 | -9.145E-12 | 0 |
| 26 | 0 | 1.8839E-05 | -2.0129E-07 | 1.1731E-09 | -3.3367E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Index: the patent says that the index is at the d line, but 11 of the 12 materials are known
  glasses or plastics that have this index at the e line (546.1 nm), and none fits the d line. For
  example, 1.43809 is the glass or plastic with 1.43700 at the d line. So the line named in the
  patent is probably wrong. It is kept here as printed.
