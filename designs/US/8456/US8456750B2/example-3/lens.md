# Zoom lens, 6 elements, 4.066 to 17.5 mm, f/2.79 to 7.08

- lens: US8456750B2/example-3
- source: US8456750B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.066 to 17.5
- f_number: 2.79 to 7.08
- half_field_deg: 39.64 to 10.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and zoom lens
manufacturing method". It has 6 elements and 5 aspheric surfaces. The focal length is 4.066 to 17.5
mm at f/2.79 to 7.08, with a half field of 39.64 to 10.52 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.066 | 2.79 | 39.64 | 10.884 | 3.652 | 1.851 |
| 2 | 8.3 | 4.13 | 22.04 | 4.102 | 8.659 | 1.753 |
| 3 | 17.5 | 7.08 | 10.52 | 0.677 | 19.286 | 1.545 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -43.2545 | 0.7 | 1.755 / 52.3 | element 1 |
| 2 | 4.325 | 1.25 | air |  |
| 3 | 15.0684 | 1.75 | 1.607 / 27 | element 2, asphere |
| 4 | -27.9154 | d4 | air | asphere |
| 5 | 4.0618 | 1.55 | 1.59201 / 67.1 | element 3, asphere |
| 6 | -17.7481 | 0 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 5.5891 | 0.8 | 1.632 / 23 | element 4 |
| 9 | 2.7855 | 0.4 | air |  |
| 10 | 4.5259 | 1 | 1.60311 / 65.4 | element 5 |
| 11 | 4.5779 | d11 | air |  |
| 12 | 14.0251 | 1.55 | 1.59201 / 67.1 | element 6 |
| 13 | -34.1713 | d13 | air | asphere |
| 14 | infinity | 1 | 1.5168 / 63.9 |  |
| 15 | infinity | 0.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.061E-03 | -2.0028E-04 | 2.7995E-05 | -1.3397E-06 |
| 4 | 0 | -4.5663E-04 | -1.3284E-04 | 1.6381E-05 | -1.0493E-06 |
| 5 | -0.755 | -5.0707E-05 | 2.0572E-05 | 0 | 0 |
| 6 | 0 | 6E-04 | 0 | 0 | 0 |
| 13 | 0 | 2.0363E-04 | -3.2867E-05 | 1.3298E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.066 | mm | 0.0163 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.219 | mm | 0.0129 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.64 deg, position 1 | 2.85 | mm | 0.057 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 8.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.121 | mm | 0.0125 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.04 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 17.5 | mm | 0.07 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.913 | mm | 0.0117 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.52 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_2` (calculated 3.1064), `bf_3` (calculated 2.87559): printed air BF equals
  the table spaces; the paraxial focus of the rounded table differs by a few hundredths.
