# Zoom lens, 16 elements, 40.8 to 147 mm, f/2.88

- lens: US9459433B2/example-5
- source: US9459433B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.8 to 147
- f_number: 2.88
- half_field_deg: 15.44 to 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and zoom lens apparatus using the
same". It has 16 elements and 4 aspheric surfaces. The focal length is 40.8 to 147 mm at f/2.88,
with a half field of 15.44 to 4.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40.8 | 2.88 | 15.44 | 2.4943 | 52.44395 | 2.50417 | 17.07154 | 2.73663 |
| 2 | 77.27 | 2.88 | 7.945 | 30.59582 | 25.5283 | 4.76227 | 13.51727 | 2.84689 |
| 3 | 147 | 2.88 | 4.15 | 51.19639 | 2 | 4.18222 | 17.35716 | 2.51489 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.9486 | 2.6 | 1.7847 / 26.29 | element 1 |
| 2 | 85.7108 | 7.71 | 1.497 / 81.61 | element 2 |
| 3 | -378.5479 | 0.15 | air |  |
| 4 | 97.2254 | 5.57 | 1.43875 / 94.93 | element 3 |
| 5 | 1550.7095 | d5 | air |  |
| 6 | -193.9455 | 3.34 | 1.8081 / 22.76 | element 4 |
| 7 | -56.1806 | 1.6 | 1.48749 / 70.23 | element 5 |
| 8 | 30.9727 | 2.72 | 1.8 / 29.84 | element 6 |
| 9 | 39.6063 | 4.62 | air |  |
| 10 | -49.0198 | 1.5 | 1.83481 / 42.73 | element 7 |
| 11 | 412.1838 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 36.8396 | 5.93 | 1.497 / 81.61 | element 8, asphere |
| 14 | -99.6733 | 7.26 | air | asphere |
| 15 | 71.6875 | 1.5 | 1.84666 / 23.78 | element 9 |
| 16 | 32.9642 | 6.89 | 1.59282 / 68.63 | element 10 |
| 17 | -48.6098 | 0.15 | air |  |
| 18 | 160.2791 | 3.34 | 1.497 / 81.61 | element 11 |
| 19 | -108.2042 | d19 | air |  |
| 20 | 612.6728 | 2 | 1.92286 / 18.9 | element 12 |
| 21 | -91.2779 | 1 | 1.7432 / 49.29 | element 13 |
| 22 | 22.2784 | d22 | air | asphere |
| 23 | -767.1005 | 1 | 1.62004 / 36.26 | element 14 |
| 24 | 27.5755 | d24 | air |  |
| 25 | 31.2366 | 7.69 | 1.8061 / 40.88 | element 15, asphere |
| 26 | -26.4752 | 1.3 | 1.64769 / 33.79 | element 16 |
| 27 | infinity | 26.8405 | air |  |
| 28 | infinity | 4 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.4143E-06 | 7.9218E-09 | 3.1335E-11 | 1.1407E-13 |
| 14 | 0 | 1.2359E-05 | 9.5589E-09 | 2.5501E-11 | 1.6154E-13 |
| 22 | -0.1354 | -8.5033E-07 | 1.0132E-09 | 6.926E-12 | -3.4094E-13 |
| 25 | -0.738 | 2.2116E-06 | -2.0812E-09 | 4.2918E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.8 | mm | 0.163 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 30.28 | mm | 0.121 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.44 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 77.27 | mm | 0.309 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 30.28 | mm | 0.121 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 30.28 | mm | 0.121 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 31.0676), `bf_2` (calculated 31.0676), `bf_3` (calculated 31.0672). The patent means
  something else, or the number was misread.
