# Zoom lens, 8 elements, 28.929 to 120.775 mm, f/4.96 to 15.45

- lens: US6570716B2/example-8
- source: US6570716B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.929 to 120.775
- f_number: 4.96 to 15.45
- half_field_deg: 37.44 to 10.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system and camera comprising
the same". It has 8 elements and 2 aspheric surfaces. The focal length is 28.929 to 120.775 mm at
f/4.96 to 15.45, with a half field of 37.44 to 10.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 28.929 | 4.96 | 37.435 | 13.02 | 6.746473 |
| 2 | 59.317 | 8.76 | 20.295 | 4.85 | 36.448671 |
| 3 | 120.775 | 15.45 | 10.205 | 0.89 | 96.532083 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.376 | 2.73 | 1.788 / 47.37 | element 1 |
| 2 | 194.662 | 0.2 | air |  |
| 3 | 27.589 | 2.1 | 1.68893 / 31.07 | element 2 |
| 4 | 1000 | 0.99 | air | asphere |
| 5 | -57.736 | 1.2 | 1.8061 / 40.92 | element 3 |
| 6 | 22.625 | 3.97 | 1.497 / 81.54 | element 4 |
| 7 | -19.36 | 0.2 | air |  |
| 8 | 25.498 | 3.61 | 1.48749 / 70.23 | element 5 |
| 9 | -15.614 | 1 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -50.559 | 2 | 1.58423 / 30.5 | element 6, asphere |
| 12 | -38.11 | 0.2 | air |  |
| 13 | -85.065 | 2.3 | 1.57501 / 41.5 | element 7 |
| 14 | -38.068 | 4.37 | air |  |
| 15 | -10.5 | 1.6 | 1.741 / 52.64 | element 8 |
| 16 | -89.626 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.10273E-04 | 6.98781E-07 | 3.49557E-09 | -1.03744E-10 |
| 11 | -69.746 | -6.60592E-05 | 8.24293E-07 | 4.54726E-09 | 4.1401E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.929 | mm | 0.116 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.74 | mm | 0.027 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 59.317 | mm | 0.237 | printed | lens table of Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.45 | mm | 0.146 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 120.775 | mm | 0.483 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 96.54 | mm | 0.386 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
