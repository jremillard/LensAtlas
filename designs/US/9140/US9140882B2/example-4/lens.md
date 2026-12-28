# Zoom lens, 15 elements, 4.05 to 176.3 mm, f/2.92 to 6.1

- lens: US9140882B2/example-4
- source: US9140882B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.05 to 176.3
- f_number: 2.92 to 6.1
- half_field_deg: 46.56 to 1.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing the zoom lens". It has 15 elements and 4 aspheric surfaces. The focal length is 4.05
to 176.3 mm at f/2.92 to 6.1, with a half field of 46.56 to 1.3 degrees. The table gives 5
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d24 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.04999 | 2.91874 | 46.56023 | 0.89998 | 35.76116 | 6.03285 | 4.83196 | 0.529848 |
| 2 | 10.79998 | 3.71182 | 20.77681 | 15.68434 | 15.85696 | 7.04324 | 11.32534 | 0.529743 |
| 3 | 27.00005 | 4.50821 | 8.53606 | 33.4857 | 7.7692 | 5.57862 | 19.98638 | 0.52958 |
| 4 | 68.80017 | 5.00673 | 3.38074 | 49.02588 | 3.30159 | 5.57862 | 24.48645 | 0.529403 |
| 5 | 176.29984 | 6.10493 | 1.29845 | 57.66328 | 1.85 | 31.56489 | 3.00019 | 0.528784 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 285.0493 | 1.8 | 1.910822 / 35.25 | element 1 |
| 2 | 71.654 | 5.4 | 1.49782 / 82.57 | element 2 |
| 3 | -297.4587 | 0.2 | air |  |
| 4 | 71.6702 | 3.1 | 1.59319 / 67.9 | element 3 |
| 5 | 377.891 | 0.1 | air |  |
| 6 | 46.5321 | 3.4 | 1.49782 / 82.57 | element 4 |
| 7 | 144.66 | d7 | air |  |
| 8 | 126.0732 | 1.1 | 1.883 / 40.66 | element 5 |
| 9 | 7.7618 | 4.62 | air |  |
| 10 | -26.4844 | 0.9 | 1.7725 / 49.62 | element 6 |
| 11 | 30.7368 | 0.2 | air |  |
| 12 | 16.3094 | 4.3 | 1.80518 / 25.45 | element 7 |
| 13 | -13.4488 | 1 | 1.883 / 40.66 | element 8 |
| 14 | 317.7485 | d14 | air |  |
| 15 | infinity | 0.75 | air | stop |
| 16 | 8.3605 | 2.5 | 1.592014 / 67.02 | element 9, asphere |
| 17 | -184.1125 | 0.2 | air | asphere |
| 18 | 12.3627 | 2.3 | 1.49782 / 82.57 | element 10 |
| 19 | -68.766 | 0.9 | 1.834 / 37.18 | element 11 |
| 20 | 7.7043 | 1.8 | air |  |
| 21 | 14.6432 | 1.9 | 1.6935 / 53.2 | element 12, asphere |
| 22 | -14.0058 | 0.8 | air | asphere |
| 23 | -16.2578 | 0.8 | 1.83481 / 42.73 | element 13 |
| 24 | 56.4077 | d24 | air |  |
| 25 | 17.2087 | 2 | 1.48749 / 70.32 | element 14 |
| 26 | -40.3417 | 0.8 | 1.801 / 34.92 | element 15 |
| 27 | -194.9438 | d27 | air |  |
| 28 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 29 | infinity | 0.39 | air |  |
| 30 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.664 | 7.9545E-05 | -7.84311E-07 | 0 |
| 17 | 0 | 9.09695E-05 | -2.2174E-06 | 0 |
| 21 | -1.2251 | -7.86911E-06 | 3.34589E-06 | -3.52335E-08 |
| 22 | -1.5292 | 2.74626E-05 | 5.56682E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.04999 | mm | 0.0162 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.52998 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 10.79998 | mm | 0.0432 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.52995 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.77681 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 27.00005 | mm | 0.108 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.52991 | mm | 0.0135 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.53606 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 68.80017 | mm | 0.275 | printed | TABLE-US-00004 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.52988 | mm | 0.0344 | printed | TABLE-US-00004 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 3.38074 deg, position 4 | 3.9 | mm | 0.078 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 176.29984 | mm | 0.705 | printed | TABLE-US-00004 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 0.52983 | mm | 0.0881 | printed | TABLE-US-00004 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 1.29845 deg, position 5 | 3.9 | mm | 0.078 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_2` (calculated 4.04999), `ih_3` (calculated 4.04998), `ih_4` (calculated
  4.04998), `ih_5` (calculated 4.05003): the printed height may be that of the image sensor, or a
  rounded field angle.
