# Miniature camera lens, 6 elements, 7.27 mm, f/2.28

- lens: US10627603B2/embodiment-5
- source: US10627603B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.27
- f_number: 2.28
- half_field_deg: 21.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 7.27 mm at f/2.28, with a half field of 21.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.192 | 0.713 | 1.544 / 55.9 | element 1, asphere |
| 2 | 6.487 | 0.334 | air | asphere |
| 3 | 11.589 | 0.502 | 1.544 / 55.9 | element 2, asphere |
| 4 | -7.018 | -0.047 | air | asphere |
| 5 | infinity | 0.175 | air | stop |
| 6 | 5.075 | 0.199 | 1.669 / 19.5 | element 3, asphere |
| 7 | 2.352 | 2.117 | air | asphere |
| 8 | 15.797 | 0.58 | 1.634 / 23.8 | element 4, asphere |
| 9 | 21.175 | 0.227 | air | asphere |
| 10 | -7.244 | 0.23 | 1.544 / 55.9 | element 5, asphere |
| 11 | 4.496 | 0.402 | air | asphere |
| 12 | -31.102 | 0.755 | 1.669 / 19.5 | element 6, asphere |
| 13 | 52.768 | 0.25 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.159 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.19157 | -4.4023E-03 | 2.1976E-04 | -1.5075E-05 | -8.5347E-05 | 7.92E-06 | 0 | 0 |
| 2 | -15.476 | -2.8399E-04 | 8.3435E-03 | -1.5209E-03 | 3.0961E-05 | -6.6665E-06 | 0 | 0 |
| 3 | 43.537 | 1.5146E-03 | 1.6637E-02 | -8.707E-03 | 2.2135E-03 | -4.9625E-04 | -5.3163E-05 | 0 |
| 4 | -15.499 | 1.6284E-02 | -7.0264E-03 | 2.2796E-03 | -1.375E-03 | 7.4272E-05 | 7.5927E-06 | 0 |
| 6 | -89.967 | -5.2917E-03 | -5.9593E-02 | 1.1185E-01 | -8.3279E-02 | 3.1658E-02 | -4.7834E-03 | 0 |
| 7 | -2.136 | -7.9793E-02 | 5.5429E-02 | 1.4095E-02 | -2.0701E-02 | 7.8115E-03 | 0 | 0 |
| 8 | 88.49 | -7.5083E-02 | 1.5832E-02 | -2.2595E-02 | 1.745E-03 | 1.055E-03 | 0 | 0 |
| 9 | -90 | -1.3382E-01 | 1.0865E-01 | -9.1334E-02 | 4.2044E-02 | -1.1077E-02 | 1.5425E-03 | -8.3068E-05 |
| 10 | 12.792 | -2.1521E-01 | 1.1792E-01 | 2.1455E-02 | -5.5322E-02 | 2.7684E-02 | -6.305E-03 | 5.5987E-04 |
| 11 | -2.6367 | -1.0643E-01 | 3.9944E-02 | 2.3274E-03 | -6.769E-03 | 2.1939E-03 | -3.0673E-04 | 1.6446E-05 |
| 12 | -90 | -4.3339E-02 | 4.7249E-02 | -3.812E-02 | 1.4549E-02 | -2.7916E-03 | 2.6774E-04 | -1.0296E-05 |
| 13 | -23.691 | -1.8035E-01 | 1.2903E-01 | -5.5888E-02 | 1.3633E-02 | -1.862E-03 | 1.3721E-04 | -4.3692E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.27 | mm | 0.0291 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.75 | mm | 0.046 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.12 | mm | 0.065 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.75 | mm | 0.054 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 94.16 | mm | 0.753 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.07 | mm | 0.0406 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -29.15 | mm | 0.233 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
