# Zoom lens, 8 elements, 6.27 to 35.75 mm, f/2.88 to 4.63

- lens: US7126762B2/example-3
- source: US7126762B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.27 to 35.75
- f_number: 2.88 to 4.63
- half_field_deg: 31.15 to 5.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system, imaging
device, and camera". It has 8 elements and 3 aspheric surfaces. The focal length is 6.27 to 35.75 mm
at f/2.88 to 4.63, with a half field of 31.15 to 5.75 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.27 | 2.88 | 31.15 | 0.7 | 20.455 | 4.043 | 4.516 | 1.09598 |
| 2 | 15.51 | 3.46 | 13.05 | 10.61 | 6.458 | 5.439 | 7.208 | 1.102003 |
| 3 | 35.75 | 4.63 | 5.75 | 19.513 | 1.3 | 16.21 | 6.278 | 1.075934 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.272 | 2.65 | 1.58913 / 61.24 | element 1 |
| 2 | 265.286 | d2 | air |  |
| 3 | 22.422 | 1 | 1.8061 / 33.27 | element 2 |
| 4 | 8.291 | 2.975 | air |  |
| 5 | -106.709 | 1.1 | 1.66547 / 55.18 | element 3, asphere |
| 6 | 8.615 | 0.72 | air | asphere |
| 7 | 8.956 | 2 | 1.84666 / 23.78 | element 4 |
| 8 | 21.731 | d8 | air |  |
| 9 | infinity | 0.81 | air | stop |
| 10 | 6.353 | 1.62 | 1.6968 / 55.48 | element 5 |
| 11 | 204.179 | 1.056 | air |  |
| 12 | 8.249 | 1.71 | 1.66547 / 55.18 | element 6, asphere |
| 13 | -114.594 | 0.63 | 1.84666 / 23.78 | element 7 |
| 14 | 4.824 | d14 | air |  |
| 15 | 13.117 | 1.85 | 1.84666 / 23.78 | element 8 |
| 16 | 133.708 | d16 | air |  |
| 17 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.83568E-04 | 1.83304E-05 | -3.13805E-07 | 1.98261E-09 |
| 6 | 0 | -3.03719E-04 | 1.89967E-05 | -1.77718E-07 | -4.73229E-10 |
| 12 | 0 | -7.36461E-04 | -3.05869E-05 | 5.66695E-07 | -1.07953E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.27 | mm | 0.0251 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 15.51 | mm | 0.062 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 35.75 | mm | 0.143 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
