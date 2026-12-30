# Zoom lens, 13 elements, 46.064 to 244.27 mm, f/4.502 to 5.801

- lens: US9720214B2/example-3
- source: US9720214B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46.064 to 244.27
- f_number: 4.502 to 5.801
- half_field_deg: 13.213 to 2.535
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Zoom lens system, imaging optical device, and
digital apparatus". It has 13 elements and 2 aspheric surfaces. The focal length is 46.064 to 244.27
mm at f/4.502 to 5.801, with a half field of 13.213 to 2.535 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d9 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 46.064 | 4.502 | 13.213 | 1.957 | 25.449 | 20.739 | 24.396751 |
| 2 | 104.83 | 4.735 | 5.89 | 41.943 | 6.685 | 14.488 | 29.678828 |
| 3 | 244.27 | 5.801 | 2.535 | 61.946 | 3.282 | 1.998 | 56.297855 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.401 | 3.545 | 1.48749 / 70.44 | element 1 |
| 2 | 848.396 | 0.1 | air |  |
| 3 | 53.797 | 1.2 | 1.84666 / 23.78 | element 2 |
| 4 | 42.478 | 5.772 | 1.497 / 81.61 | element 3 |
| 5 | 285.669 | d5 | air |  |
| 6 | -3956.181 | 0.8 | 1.83481 / 42.72 | element 4 |
| 7 | 20.081 | 1.225 | air |  |
| 8 | 22.982 | 1.922 | 1.84666 / 23.78 | element 5 |
| 9 | 55.718 | d9 | air |  |
| 10 | infinity | 3.32 | air | stop |
| 11 | -63.156 | 0.81 | 1.8061 / 33.27 | element 6 |
| 12 | 14.56 | 2.11 | 1.84666 / 23.78 | element 7 |
| 13 | 53.114 | 2 | air |  |
| 14 | 39.495 | 1.631 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -223.806 | 8.117 | air | asphere |
| 16 | 76.03 | 0.8 | 1.84666 / 23.78 | element 9 |
| 17 | 29.942 | 3.34 | 1.497 / 81.61 | element 10 |
| 18 | -26.869 | 0.4 | air |  |
| 19 | 91.632 | 2.465 | 1.497 / 81.61 | element 11 |
| 20 | -31.521 | d20 | air |  |
| 21 | -938.439 | 1.8 | 1.92286 / 20.88 | element 12 |
| 22 | -29.827 | 0.81 | 1.83481 / 42.72 | element 13 |
| 23 | 22.541 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -2.1742E-05 | -3.1752E-07 | -5.7716e-09 | -6.71e-11 |
| 15 | 0 | 1.204E-05 | -2.5037E-07 | -6.9898e-09 | -4.6936e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.064 | mm | 0.184 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 24.395 | mm | 0.0976 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 104.83 | mm | 0.419 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 244.27 | mm | 0.977 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
