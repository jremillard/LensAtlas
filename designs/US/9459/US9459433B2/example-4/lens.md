# Zoom lens, 16 elements, 40.81 to 147 mm, f/2.88

- lens: US9459433B2/example-4
- source: US9459433B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.81 to 147
- f_number: 2.88
- half_field_deg: 15.43 to 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and zoom lens apparatus using the
same". It has 16 elements and 4 aspheric surfaces. The focal length is 40.81 to 147 mm at f/2.88,
with a half field of 15.43 to 4.15 degrees. The table gives 3 positions.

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
| 1 | 40.81 | 2.88 | 15.43 | 2.56328 | 53.22784 | 2.5 | 17.30858 | 3.06837 |
| 2 | 77.27 | 2.88 | 7.975 | 30.41889 | 25.3723 | 4.62391 | 14.85531 | 3.39767 |
| 3 | 147 | 2.88 | 4.15 | 53.87892 | 1.91217 | 3.89046 | 16.1946 | 2.79195 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.0268 | 2.6 | 1.7847 / 26.29 | element 1 |
| 2 | 86.6508 | 7.76 | 1.497 / 81.61 | element 2 |
| 3 | -321.6069 | 0.15 | air |  |
| 4 | 96.8154 | 5.26 | 1.43875 / 94.93 | element 3 |
| 5 | 624.2467 | d5 | air |  |
| 6 | -227.2066 | 3.37 | 1.8081 / 22.76 | element 4 |
| 7 | -59.4074 | 1.6 | 1.48749 / 70.23 | element 5 |
| 8 | 30.8341 | 2.75 | 1.8 / 29.84 | element 6 |
| 9 | 39.2048 | 4.99 | air |  |
| 10 | -49.6375 | 1.5 | 1.83481 / 42.73 | element 7 |
| 11 | 458.1191 | d11 | air |  |
| 12 | infinity | 1.8 | air | stop |
| 13 | 39.4392 | 5.76 | 1.497 / 81.61 | element 8, asphere |
| 14 | -87.6954 | 7.98 | air | asphere |
| 15 | 70.3121 | 1.5 | 1.84666 / 23.78 | element 9 |
| 16 | 32.8253 | 6.58 | 1.59282 / 68.63 | element 10 |
| 17 | -51.5148 | 0.15 | air |  |
| 18 | 129.4168 | 3.1 | 1.497 / 81.61 | element 11 |
| 19 | -94.067 | d19 | air |  |
| 20 | 789.7458 | 2 | 1.92286 / 18.9 | element 12 |
| 21 | -86.5458 | 1 | 1.7432 / 49.29 | element 13 |
| 22 | 21.6608 | d22 | air | asphere |
| 23 | -356.0768 | 1 | 1.62004 / 36.26 | element 14 |
| 24 | 28.8 | d24 | air |  |
| 25 | 31.6086 | 9.58 | 1.8061 / 40.88 | element 15, asphere |
| 26 | -24 | 1.3 | 1.64769 / 33.79 | element 16 |
| 27 | infinity | 26.0632 | air |  |
| 28 | infinity | 4 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -3.1251E-06 | -3.8756E-10 | 5.5927E-11 | -1.4099E-13 |
| 14 | 0 | 1.0047E-05 | -3.039E-10 | 5.4533E-11 | -1.3296E-13 |
| 22 | -0.0326 | -2.5854E-06 | 2.4119E-09 | -7.1028E-11 | 1.4991E-13 |
| 25 | -0.7171 | 7.9298E-07 | -2.8322E-09 | 2.5344E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.81 | mm | 0.163 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 29.5 | mm | 0.118 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.43 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 77.27 | mm | 0.309 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 29.5 | mm | 0.118 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 29.5 | mm | 0.118 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 30.2902), `bf_2` (calculated 30.2902), `bf_3` (calculated 30.29). The patent means
  something else, or the number was misread.
