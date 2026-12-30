# Zoom lens, 9 elements, 1 to 2.94 mm, f/3.03 to 6.03

- lens: US10551601B2/example-2
- source: US10551601B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.94
- f_number: 3.03 to 6.03
- half_field_deg: 43.2 to 16.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and a manufacturing
method of the zoom lens". It has 9 elements and 4 aspheric surfaces. The focal length is 1 to 2.94
mm at f/3.03 to 6.03, with a half field of 43.2 to 16.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.03 | 43.2 | 1.90212 | 0.41369 | 0.38614 | 0.8612 |
| 2 | 1.53 | 3.99 | 30.7 | 0.98604 | 0.35509 | 0.44474 | 1.45446 |
| 3 | 2.94 | 6.03 | 16.9 | 0.16214 | 0.19202 | 0.60782 | 3.10802 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2883 | 0.092 | 1.8061 / 40.74 | element 1 |
| 2 | 0.7373 | 0.6564 | air | asphere |
| 3 | -9.1361 | 0.0675 | 1.72916 / 54.61 | element 2 |
| 4 | 3.9033 | 0.0123 | air |  |
| 5 | 1.7362 | 0.2331 | 1.80809 / 22.74 | element 3 |
| 6 | 6.0369 | d6 | air |  |
| 7 | infinity | 0.0307 | air | stop |
| 8 | 0.8589 | 0.2822 | 1.58913 / 61.2 | element 4, asphere |
| 9 | -7.278 | 0.0491 | air | asphere |
| 10 | 1.6834 | 0.2331 | 1.58267 / 46.48 | element 5 |
| 11 | -1.8084 | 0.0675 | 1.801 / 34.92 | element 6 |
| 12 | 0.7855 | 0.0859 | air |  |
| 13 | 2.57 | 0.2025 | 1.48749 / 70.31 | element 7 |
| 14 | -1.2299 | d14 | air |  |
| 15 | -7.9755 | 0.0736 | 1.673 / 38.15 | element 8 |
| 16 | 5.2416 | d16 | air |  |
| 17 | 2.8221 | 0.1411 | 1.58913 / 61.22 | element 9, asphere |
| 18 | 6.9412 | d18 | air |  |
| 19 | infinity | 0.0429 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.092 | air |  |
| 21 | infinity | 0.0429 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.0307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4124 | 1.484E-02 | 2.93833E-02 | 0 | 0 |
| 8 | -0.408 | -1.48182E-02 | 0 | 1.22878E-01 | 3.62602E-02 |
| 9 | 0 | 9.86346E-02 | 0 | 0 | 0 |
| 17 | 0 | -1.85798E-02 | 6.87964E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.04 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 43.2 deg, position 1 | 0.89 | mm | 0.0178 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 1.53 | mm | 0.00612 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.63 | mm | 0.00652 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 2.94 | mm | 0.0118 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.29 | mm | 0.0132 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
