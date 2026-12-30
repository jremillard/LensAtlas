# Zoom lens, 6 elements, 24.83 to 100.01 mm, f/5.58 to 12.91

- lens: US7173770B2/data-3
- source: US7173770B2
- example: Numerical Data 3, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.83 to 100.01
- f_number: 5.58 to 12.91
- half_field_deg: 41.85 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and imaging apparatus using the same".
It has 6 elements and 3 aspheric surfaces. The focal length is 24.83 to 100.01 mm at f/5.58 to
12.91, with a half field of 41.85 to 12.1 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 24.83 | 5.58 | 41.85 | 1.53 | 2.25 | 12.51 | 6.679556 |
| 2 | 49.88 | 8.46 | 23.2 | 4.51 | 3.44 | 6.96 | 27.154534 |
| 3 | 100.01 | 12.91 | 12.1 | 10.62 | 4.22 | 3.5 | 60.87053 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.256 | 1 | 1.68893 / 31.07 | element 1 |
| 2 | -50.557 | 0.2 | air |  |
| 3 | 21.8 | 2.46 | 1.48749 / 70.23 | element 2 |
| 4 | -33.759 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -9.679 | 1 | 1.72916 / 54.68 | element 3 |
| 7 | -95.617 | 0.2 | air |  |
| 8 | 46.686 | 3 | 1.51742 / 52.43 | element 4 |
| 9 | -17.418 | 0.2 | air |  |
| 10 | 116.948 | 3.5 | 1.58913 / 61.28 | element 5, asphere |
| 11 | -10.916 | d11 | air | asphere |
| 12 | -13.337 | 1.5 | 1.7432 / 49.34 | element 6, asphere |
| 13 | 114.203 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -7.8546E-05 | -9.9824E-07 | 2.4247E-08 | -1.4068E-10 |
| 11 | 0 | 7.5903E-05 | 5.8299E-07 | -1.5682E-08 | 3.0052E-10 |
| 12 | 0 | 7.0522E-05 | 5.484E-07 | -4.5184E-09 | 2.3416E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.83 | mm | 0.0993 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.85 deg, position 1 | 21.63 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 49.88 | mm | 0.2 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.2 deg, position 2 | 21.63 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 100.01 | mm | 0.4 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.1 deg, position 3 | 21.63 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 10, A6. The table gives 9.9824E-07, and this file uses -9.9824E-07
  (another sign). Of all changes of one number it makes the picture sharpest: the blur on the axis
  is about 5 times smaller, and over the field about 11 times.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 19.9554): the printed height may be that of the image
  sensor, or a rounded field angle.
