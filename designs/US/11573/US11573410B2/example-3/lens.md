# Zoom lens, 23 elements, 13.99 to 39.97 mm, f/2.8

- lens: US11573410B2/example-3
- source: US11573410B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 13.99 to 39.97
- f_number: 2.8
- half_field_deg: 48.02 to 21.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus, image pickup apparatus,
method of correcting change in focal position, and storage medium". It has 23 elements and one
aspheric surface. The focal length is 13.99 to 39.97 mm at f/2.8, with a half field of 48.02 to
21.26 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 30.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d17 | d24 | d29 |
|---|---|---|---|---|---|---|
| 1 | 13.99 | 2.8 | 48.02 | 2.09 | 28.66 | 8.67 |
| 2 | 39.97 | 2.8 | 21.26 | 26.84 | 1.2 | 11.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.409 | 2.5 | 1.772491 / 49.6 | element 1, asphere |
| 2 | 29.52 | 16.93 | air |  |
| 3 | 63.802 | 2 | 1.772491 / 49.6 | element 2 |
| 4 | 31.287 | 18.01 | air |  |
| 5 | -56.871 | 2 | 1.589121 / 61.1 | element 3 |
| 6 | -559.99 | 1.5 | air |  |
| 7 | 70.893 | 5.61 | 1.922851 / 18.9 | element 4 |
| 8 | 200.025 | 3.93 | air |  |
| 9 | 804.203 | 7.7 | 1.487488 / 70.2 | element 5 |
| 10 | -75.009 | 5.45 | air |  |
| 11 | 463.19 | 2 | 1.846651 / 23.8 | element 6 |
| 12 | 41.368 | 12 | 1.487488 / 70.2 | element 7 |
| 13 | -175.227 | 0.15 | air |  |
| 14 | 95.756 | 11.57 | 1.496996 / 81.5 | element 8 |
| 15 | -56.664 | 0.15 | air |  |
| 16 | 47.943 | 4.19 | 1.772491 / 49.6 | element 9 |
| 17 | 110.525 | d17 | air |  |
| 18 | 447.083 | 1.2 | 1.754996 / 52.3 | element 10 |
| 19 | 22.758 | 4.32 | air |  |
| 20 | -117.751 | 1.2 | 1.496996 / 81.5 | element 11 |
| 21 | 22.853 | 4.01 | 1.784688 / 26.3 | element 12 |
| 22 | 101.016 | 4.25 | air |  |
| 23 | -25.396 | 1.2 | 1.833995 / 37.2 | element 13 |
| 24 | -34.691 | d24 | air |  |
| 25 | 216.389 | 2.74 | 1.649995 / 65.5 | element 14 |
| 26 | -97.018 | 0.2 | air |  |
| 27 | 62.541 | 5.17 | 1.496996 / 81.5 | element 15 |
| 28 | -37.393 | 1.4 | 1.833995 / 37.2 | element 16 |
| 29 | -90.52 | d29 | air |  |
| 30 | infinity | 1.42 | air | stop |
| 31 | 44.514 | 5.87 | 1.761814 / 26.5 | element 17 |
| 32 | -57.831 | 1.5 | 1.720465 / 34.7 | element 18 |
| 33 | 37.064 | 10.68 | air |  |
| 34 | 129.264 | 1.5 | 1.833995 / 37.2 | element 19 |
| 35 | 44.467 | 5.52 | 1.496996 / 81.5 | element 20 |
| 36 | -47.21 | 5.45 | air |  |
| 37 | 38.045 | 5.67 | 1.496996 / 81.5 | element 21 |
| 38 | -29.137 | 1.5 | 1.833995 / 37.2 | element 22 |
| 39 | 34.796 | 5 | air |  |
| 40 | 42.347 | 6.97 | 1.487488 / 70.2 | element 23 |
| 41 | -38.007 | 40.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.8664E-06 | -6.57382E-10 | 8.07136E-13 | -4.17237E-16 | 1.14703E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.99 | mm | 0.056 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.01 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.02 deg, position 1 | 15.55 | mm | 0.311 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 39.97 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.01 | mm | 0.16 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.26 deg, position 2 | 15.55 | mm | 0.311 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height,
  refractive indices.
- The patent gives every air space nd = 1.00027, so its glass indices are absolute; here they are
  divided by 1.00027 to be relative to air.
- **Doubtful value** `ih_1` (calculated 14.8128): the printed height is that without distortion.
- **Doubtful value** `ih_2` (calculated 16.3242): printed 15.55; the chief ray at 21.26 degrees
  lands at 16.32 (tele distortion).
