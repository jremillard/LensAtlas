# Zoom lens, 8 elements, 14.49 to 40.53 mm, f/3.64 to 5.82

- lens: US8786958B2/embodiment-2
- source: US8786958B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.53
- f_number: 3.64 to 5.82
- half_field_deg: 40.49 to 14.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 8 elements and 12 aspheric surfaces. The focal length is 14.49
to 40.53 mm at f/3.64 to 5.82, with a half field of 40.49 to 14.64 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4901 | 3.64074 | 40.4927 | 18.9211 | 2.7282 | 4.6867 | 14.198862 |
| 2 | 24.2339 | 5.3047 | 24.1419 | 7.5672 | 8.4782 | 5.5992 | 14.199142 |
| 3 | 40.5301 | 5.82455 | 14.6372 | 0.7785 | 17.75 | 7.1264 | 14.199362 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 0.9 | 1.80139 / 45.4 | element 1, asphere |
| 2 | 9.998 | 3.6458 | air | asphere |
| 3 | 17.1661 | 1.6586 | 2.0196 / 21.5 | element 2, asphere |
| 4 | 29.1121 | d4 | air | asphere |
| 5 | 16.4263 | 1.9777 | 1.694 / 56.3 | element 3, asphere |
| 6 | -37.2029 | 1.0099 | air | asphere |
| 7 | infinity | 3.0952 | air | stop |
| 8 | 15.7737 | 0.4 | 1.8061 / 33.3 | element 4 |
| 9 | 6.7005 | 3.0819 | 1.497 / 81.6 | element 5 |
| 10 | -12.1564 | 0.5 | air |  |
| 11 | -51.8492 | 0.4 | 1.54 / 56 | element 6, asphere |
| 12 | 13.417 | d12 | air | asphere |
| 13 | -45.6719 | 0.6 | 1.854 / 40.4 | element 7, asphere |
| 14 | 27.2499 | d14 | air | asphere |
| 15 | 49.8037 | 3.6435 | 1.88202 / 37.2 | element 8, asphere |
| 16 | -35.9803 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.9998E-05 | -1.04256E-07 | 0 | 0 |
| 2 | 0 | -6.96893E-05 | 1.56825E-07 | 0 | 0 |
| 3 | 0 | -1.27736E-04 | 3.82918E-08 | 3.40099E-09 | 1.5294E-11 |
| 4 | 0 | -1.27866E-04 | -3.91493E-08 | 0 | 0 |
| 5 | 0 | -1.22736E-04 | 2.80029E-07 | 0 | 0 |
| 6 | 0 | -1.87434E-05 | 7.93029E-07 | 6.67886E-09 | -1.0649E-10 |
| 11 | 0 | 6.74583E-05 | 2.66175E-06 | 0 | 0 |
| 12 | 0 | 1.47632E-04 | 2.24492E-06 | -4.80293E-08 | -3.38541E-09 |
| 13 | 0 | -1.23586E-05 | -7.1756E-07 | 0 | 0 |
| 14 | 0 | 5.15318E-06 | -7.41915E-07 | 0 | 0 |
| 15 | 0 | -2.58144E-05 | 3.97612E-07 | -1.98671E-09 | 5.32957E-12 |
| 16 | 0 | -2.41032E-05 | 2.20393E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4901 | mm | 0.058 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.4927 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 24.2339 | mm | 0.0969 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.1419 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 40.5301 | mm | 0.162 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.6372 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
