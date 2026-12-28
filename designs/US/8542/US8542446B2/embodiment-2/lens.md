# Zoom lens, 14 elements, 4.45 to 49.084 mm, f/3.44 to 6.16

- lens: US8542446B2/embodiment-2
- source: US8542446B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.45 to 49.084
- f_number: 3.44 to 6.16
- half_field_deg: 42.9 to 4.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 14 elements and 6 aspheric surfaces. The focal length is 4.45 to 49.084 mm at f/3.44 to 6.16,
with a half field of 42.9 to 4.56 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4498 | 3.44101 | 42.8989 | 0.3 | 19.1524 | 1.6677 | 2.7478 | 0.487193 |
| 2 | 14.85 | 4.73422 | 14.5685 | 8.1432 | 6.157 | 4.6342 | 3.9176 | 0.486716 |
| 3 | 49.0837 | 6.16062 | 4.5571 | 17.4571 | 0.3 | 6.6017 | 5.2743 | 0.455779 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.0832 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 20.5466 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 20.5466 | 2.6455 | 1.497 / 81.6 | element 3 |
| 4 | 152.8588 | 0.15 | air |  |
| 5 | 24.6383 | 1.6628 | 1.72916 / 54.7 | element 4 |
| 6 | 107.3048 | d6 | air |  |
| 7 | 49.1549 | 0.5 | 1.87702 / 37 | element 5, asphere |
| 8 | 5.5424 | 3.719 | air | asphere |
| 9 | -10.6489 | 0.3 | 1.72916 / 54.7 | element 6 |
| 10 | 112.5609 | 0.2246 | air |  |
| 11 | 20.7143 | 1.2904 | 1.94595 / 18 | element 7 |
| 12 | -81.8186 | d12 | air |  |
| 13 | 5.4368 | 1.8713 | 1.58332 / 59.1 | element 8, asphere |
| 14 | -22.3622 | 0.4026 | air | asphere |
| 15 | 6.5788 | 1.4536 | 1.497 / 81.6 | element 9 |
| 16 | 46.9102 | 0.01 | 1.56732 / 42.8 | element 10 |
| 17 | 46.9102 | 0.3 | 1.90366 / 31.3 | element 11 |
| 18 | 4.1736 | 0.3041 | air |  |
| 19 | 7.923 | 1.0735 | 1.52996 / 55.8 | element 12 |
| 20 | -15.7198 | 0.4 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | 19.4014 | 0.5 | 1.883 / 40.8 | element 13 |
| 23 | 5.5605 | d23 | air |  |
| 24 | 9.905 | 2.2741 | 1.52996 / 55.8 | element 14, asphere |
| 25 | -84.4941 | 2.2577 | air | asphere |
| 26 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -6.8226E-04 | 3.42662E-05 | -7.06863E-07 | 5.24073E-09 | 0 |
| 8 | 0 | -8.55257E-04 | -2.08462E-06 | 2.57595E-06 | -7.8671E-08 | 0 |
| 13 | 0 | -7.38915E-04 | 6.12372E-06 | -7.45037E-06 | 7.92758E-07 | -5.225E-08 |
| 14 | 0 | 1.71678E-04 | 7.80329E-06 | -4.99088E-06 | 3.22395E-07 | -2.42946E-08 |
| 24 | 0 | -4.14254E-04 | 1.04417E-04 | -5.96937E-06 | 1.472E-07 | -3.27839E-09 |
| 25 | 0 | -8.5074E-04 | 9.56957E-05 | -5.15879E-06 | 3.50417E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4498 | mm | 0.0178 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.48722 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.8989 deg, position 1 | 3.5 | mm | 0.07 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 14.85 | mm | 0.0594 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.48685 | mm | 0.00743 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.5685 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 49.0837 | mm | 0.196 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.45643 | mm | 0.0245 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.5571 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
