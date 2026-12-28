# Zoom lens, 11 elements, 6 to 17.7 mm, f/2.88 to 4.63

- lens: US11789247B2/example-6
- source: US11789247B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 17.7
- f_number: 2.88 to 4.63
- half_field_deg: 47.2 to 24.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
11 elements and 4 aspheric surfaces. The focal length is 6 to 17.7 mm at f/2.88 to 4.63, with a half
field of 47.2 to 24.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.88 | 47.2 | 13.66 | 1.75 | 3.04 | 6.17 |
| 2 | 9.68 | 3.55 | 37.77 | 6.31 | 4.47 | 6.26 | 5.38 |
| 3 | 17.7 | 4.63 | 24.03 | 1.19 | 8.66 | 13.91 | 2.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.349 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 7.466 | 2.6 | air |  |
| 3 | 14.429 | 0.7 | 1.59201 / 67 | element 2 |
| 4 | 7.083 | 3.98 | air | asphere |
| 5 | -14.502 | 0.5 | 1.497 / 81.5 | element 3 |
| 6 | 103.808 | 0.1 | air |  |
| 7 | 24.117 | 1.66 | 2.00069 / 25.5 | element 4 |
| 8 | -220.82 | d8 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 8.782 | 2.56 | 1.76802 / 49.2 | element 5, asphere |
| 11 | -29.057 | 1.41 | air | asphere |
| 12 | -23.872 | 0.4 | 1.883 / 40.8 | element 6 |
| 13 | 6.752 | 2.85 | 1.497 / 81.5 | element 7 |
| 14 | -19.076 | 0.15 | air |  |
| 15 | 16.287 | 0.4 | 1.91082 / 35.3 | element 8 |
| 16 | 8.035 | 3.33 | 1.497 / 81.5 | element 9 |
| 17 | -12.166 | d17 | air |  |
| 18 | 102.415 | 0.4 | 1.59201 / 67 | element 10 |
| 19 | 13.404 | d19 | air | asphere |
| 20 | 258.282 | 2.16 | 1.72916 / 54.7 | element 11 |
| 21 | -25.288 | d21 | air |  |
| 22 | infinity | 0.59 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.71 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 25 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -3.09011E-04 | -2.63028E-06 | -2.28712E-07 | 5.66325E-09 | -1.13428E-10 |
| 10 | 0 | -7.27532E-05 | -4.31905E-07 | 3.97968E-08 | -1.80914E-09 | 0 |
| 11 | 0 | 1.62323E-04 | -1.35545E-06 | 3.64737E-08 | -1.79186E-09 | 0 |
| 19 | 0 | 1.60864E-04 | -2.91579E-06 | 9.20228E-08 | -2.14039E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.2 deg, position 1 | 6.48 | mm | 0.13 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 9.68 | mm | 0.0387 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.01 | mm | 0.032 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 37.77 deg, position 2 | 7.5 | mm | 0.15 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 17.7 | mm | 0.0708 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.57 | mm | 0.0223 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 24.03 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.56215), `ih_2` (calculated 7.10959): the printed height
  is that without distortion.
