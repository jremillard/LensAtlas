# Zoom lens, 16 elements, 40.8 to 147 mm, f/2.88

- lens: US9459433B2/example-6
- source: US9459433B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.8 to 147
- f_number: 2.88
- half_field_deg: 15.46 to 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and zoom lens apparatus using the
same". It has 16 elements and 4 aspheric surfaces. The focal length is 40.8 to 147 mm at f/2.88,
with a half field of 15.46 to 4.15 degrees. The table gives 3 positions.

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
| 1 | 40.8 | 2.88 | 15.455 | 2.34098 | 50.26307 | 2.66816 | 17.34047 | 2.73571 |
| 2 | 77.27 | 2.88 | 7.95 | 34.50748 | 23.99478 | 4.95293 | 14.07832 | 2.81059 |
| 3 | 147 | 2.88 | 4.15 | 58.1265 | 2 | 4.50967 | 18.29205 | 2.42016 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.7532 | 2.6 | 1.7847 / 26.29 | element 1 |
| 2 | 92.0959 | 7.13 | 1.497 / 81.61 | element 2 |
| 3 | -543.5955 | 0.15 | air |  |
| 4 | 116.3793 | 5.26 | 1.497 / 81.61 | element 3 |
| 5 | infinity | d5 | air |  |
| 6 | -198.3662 | 3.27 | 1.8081 / 22.76 | element 4 |
| 7 | -55.3083 | 1.6 | 1.48749 / 70.23 | element 5 |
| 8 | 32.8388 | 2.53 | 1.8 / 29.84 | element 6 |
| 9 | 40.4495 | 4.51 | air |  |
| 10 | -46.4774 | 1.5 | 1.83481 / 42.73 | element 7 |
| 11 | infinity | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 39.7338 | 5.95 | 1.497 / 81.61 | element 8, asphere |
| 14 | -88.2841 | 8.36 | air | asphere |
| 15 | 70.0524 | 1.5 | 1.84666 / 23.78 | element 9 |
| 16 | 32.5908 | 6.83 | 1.59282 / 68.63 | element 10 |
| 17 | -54.5203 | 0.15 | air |  |
| 18 | 116.4107 | 3.41 | 1.497 / 81.61 | element 11 |
| 19 | -95.2276 | d19 | air |  |
| 20 | 1154.3052 | 2.08 | 1.92286 / 18.9 | element 12 |
| 21 | -81.1301 | 1 | 1.7432 / 49.29 | element 13 |
| 22 | 22.0464 | d22 | air | asphere |
| 23 | -540.5144 | 1 | 1.62004 / 36.26 | element 14 |
| 24 | 28.0696 | d24 | air |  |
| 25 | 31.5339 | 11.06 | 1.8061 / 40.88 | element 15, asphere |
| 26 | -21.8578 | 1.3 | 1.64769 / 33.79 | element 16 |
| 27 | infinity | 25.4228 | air |  |
| 28 | infinity | 4 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.5171E-06 | 1.1539E-08 | -3.1786E-12 | 1.9839E-13 |
| 14 | 0 | 1.0771E-05 | 1.2721E-08 | -1.3493E-11 | 2.5624E-13 |
| 22 | -0.1328 | -1.1938E-06 | 4.5239E-09 | -4.0899E-11 | 6.4284E-14 |
| 25 | -0.8952 | 1.413E-06 | -1.221E-09 | -3.8678E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.8 | mm | 0.163 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 28.86 | mm | 0.115 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.455 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 77.27 | mm | 0.309 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 28.86 | mm | 0.115 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 28.86 | mm | 0.115 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 29.6498), `bf_2` (calculated 29.6497), `bf_3` (calculated 29.649). The patent means
  something else, or the number was misread.
