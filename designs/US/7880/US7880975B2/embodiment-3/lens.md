# Zoom lens, 11 elements, 4.34 to 128.99 mm, f/2.09 to 5.55

- lens: US7880975B2/embodiment-3
- source: US7880975B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.34 to 128.99
- f_number: 2.09 to 5.55
- half_field_deg: 41.45 to 1.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging device having same". It
has 11 elements and 6 aspheric surfaces. The focal length is 4.34 to 128.99 mm at f/2.09 to 5.55,
with a half field of 41.45 to 1.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.34 | 2.09 | 41.45 | 0.8 | 18.92 | 12.99 | 3.63 | 5.43 |
| 2 | 8.59 | 2.61 | 24.02 | 7.67 | 11.47 | 7.17 | 10.75 | 7.58 |
| 3 | 128.99 | 5.55 | 1.7 | 29.7 | 0.22 | 0.73 | 28.04 | 0.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.765 | 1.7 | 1.84666 / 23.9 | element 1 |
| 2 | 36.943 | 5.72 | 1.43875 / 95 | element 2 |
| 3 | -422.109 | 0.1 | air |  |
| 4 | 30.32 | 5.16 | 1.618 / 63.3 | element 3, asphere |
| 5 | 217.098 | d5 | air |  |
| 6 | -66.412 | 1 | 2.0033 / 28.3 | element 4, asphere |
| 7 | 8.486 | 3.77 | air | asphere |
| 8 | -21.436 | 0.9 | 1.62041 / 60.3 | element 5 |
| 9 | 14.912 | 2.04 | 1.92286 / 18.9 | element 6 |
| 10 | -64.874 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 7.507 | 3.68 | 1.801 / 35 | element 7, asphere |
| 13 | 234.148 | 0.7 | air |  |
| 14 | 90.643 | 0.6 | 2.0033 / 28.3 | element 8, asphere |
| 15 | 5.015 | 3.6 | 1.497 / 81.5 | element 9 |
| 16 | infinity | d16 | air |  |
| 17 | 25.113 | 4.16 | 1.816 / 46.6 | element 10, asphere |
| 18 | -11.264 | 0.5 | 1.84666 / 23.9 | element 11 |
| 19 | -22.082 | d19 | air |  |
| 20 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 21 | infinity | 3.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.690232 | 2.08798E-06 | 1.5247E-09 | -1.66372E-12 | 4.95226E-15 |
| 6 | 53.567 | 3.77703E-05 | 4.79667E-06 | -8.42688E-08 | 5.07479E-10 |
| 7 | 0.396248 | -2.52616E-04 | 1.86061E-06 | 2.44011E-07 | -6.90715E-09 |
| 12 | -1.21201 | 3.04721E-04 | 2.56533E-06 | 1.20723E-08 | 2.37557E-11 |
| 14 | -1349.17 | 4.18104E-05 | -1.16105E-05 | 4.11624E-07 | -4.08921E-09 |
| 17 | 0.158077 | -5.01736E-05 | 1.26146E-07 | -1.59819E-09 | 1.42237E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.34 | mm | 0.0174 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.45 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 8.59 | mm | 0.0344 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.55 | mm | 0.0462 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.02 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 128.99 | mm | 0.516 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.49 | mm | 0.0645 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.7 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
- **Doubtful value** `ih_2` (calculated 4.13114): the printed height is that without distortion.
