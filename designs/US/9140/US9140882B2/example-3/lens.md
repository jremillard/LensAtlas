# Zoom lens, 15 elements, 4.05 to 176.3 mm, f/2.92 to 6.1

- lens: US9140882B2/example-3
- source: US9140882B2
- example: Example 3, TABLE-US-00003 in text.md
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
| 1 | 4.04999 | 2.91874 | 46.56059 | 0.9 | 35.76116 | 5.95353 | 4.83329 | 0.530285 |
| 2 | 10.79998 | 3.71182 | 20.77613 | 15.68436 | 15.85696 | 6.96392 | 11.32668 | 0.530462 |
| 3 | 27.00005 | 4.50821 | 8.53607 | 33.48573 | 7.7692 | 5.4993 | 19.98772 | 0.530656 |
| 4 | 68.80017 | 5.00673 | 3.38091 | 49.0259 | 3.30159 | 5.4993 | 24.48778 | 0.530721 |
| 5 | 176.29984 | 6.10493 | 1.29844 | 57.66331 | 1.85 | 31.48557 | 3.00152 | 0.530657 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 227.6993 | 1.8 | 1.910822 / 35.25 | element 1 |
| 2 | 67.7805 | 5.5 | 1.49782 / 82.57 | element 2 |
| 3 | -462.0134 | 0.2 | air |  |
| 4 | 79.2518 | 3.1 | 1.59319 / 67.9 | element 3 |
| 5 | 469.5092 | 0.1 | air |  |
| 6 | 45.4477 | 3.4 | 1.49782 / 82.57 | element 4 |
| 7 | 163.8389 | d7 | air |  |
| 8 | 128.1731 | 1.1 | 1.883 / 40.66 | element 5 |
| 9 | 7.8146 | 4.62 | air |  |
| 10 | -26.5827 | 0.9 | 1.7725 / 49.62 | element 6 |
| 11 | 31.5337 | 0.2 | air |  |
| 12 | 16.3913 | 4.4 | 1.80518 / 25.45 | element 7 |
| 13 | -13.3349 | 1 | 1.883 / 40.66 | element 8 |
| 14 | 255.5415 | d14 | air |  |
| 15 | infinity | 0.75 | air | stop |
| 16 | 8.1123 | 2.5 | 1.592014 / 67.02 | element 9, asphere |
| 17 | -479.6573 | 0.2 | air | asphere |
| 18 | 12.1924 | 2.4 | 1.49782 / 82.57 | element 10 |
| 19 | -97.0365 | 0.9 | 1.834 / 37.18 | element 11 |
| 20 | 6.8185 | 1.8 | air |  |
| 21 | 11.3879 | 1.9 | 1.6935 / 53.2 | element 12, asphere |
| 22 | -17.3247 | 0.8 | air | asphere |
| 23 | -25.9239 | 0.8 | 1.83481 / 42.73 | element 13 |
| 24 | 29.4116 | d24 | air |  |
| 25 | 17.1867 | 2 | 1.48749 / 70.32 | element 14 |
| 26 | -39.1837 | 0.8 | 1.801 / 34.92 | element 15 |
| 27 | -186.1871 | d27 | air |  |
| 28 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 29 | infinity | 0.39 | air |  |
| 30 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.0219 | -1.13492E-04 | -1.50547E-06 | 0 |
| 17 | 0 | 1.30617E-06 | 6.66535E-07 | 0 |
| 21 | -1.7035 | -1.60639E-05 | 9.72826E-06 | 2.94596E-08 |
| 22 | 2.9454 | 7.38192E-05 | 1.10077E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.04999 | mm | 0.0162 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.52998 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10.79998 | mm | 0.0432 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.52995 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.77613 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 27.00005 | mm | 0.108 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.52991 | mm | 0.0135 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.53607 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 68.80017 | mm | 0.275 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.52988 | mm | 0.0344 | printed | TABLE-US-00003 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 3.38091 deg, position 4 | 3.9 | mm | 0.078 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 176.29984 | mm | 0.705 | printed | TABLE-US-00003 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 0.52983 | mm | 0.0881 | printed | TABLE-US-00003 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 1.29844 deg, position 5 | 3.9 | mm | 0.078 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_2` (calculated 4.05009), `ih_3` (calculated 4.05011), `ih_4` (calculated
  4.05011), `ih_5` (calculated 4.05003): the printed height may be that of the image sensor, or a
  rounded field angle.
