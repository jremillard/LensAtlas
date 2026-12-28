# Zoom lens, 14 elements, 72.1 to 203.54 mm, f/4.12

- lens: US9507169B2/example-8
- source: US9507169B2
- example: Example 8, TABLE-US-00022 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 203.54
- f_number: 4.12
- half_field_deg: 11.02 to 3.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens and imaging apparatus". It has 14
elements and 2 aspheric surfaces. The focal length is 72.1 to 203.54 mm at f/4.12, with a half field
of 11.02 to 3.82 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.12 | 11.02 | 1.5 | 17.909 | 10.049 | 15.516 |
| 2 | 119.96 | 4.12 | 6.49 | 59.243 | 18.098 | 2.856 | 22.71 |
| 3 | 203.54 | 4.12 | 3.82 | 82.909 | 1.5 | 2.508 | 23.058 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.657 | 4.131 | 1.618 / 63.4 | element 1 |
| 2 | -2798.9 | 0.2 | air |  |
| 3 | 134.158 | 1.5 | 1.7015 / 41.15 | element 2 |
| 4 | 54.357 | 6.456 | 1.497 / 81.61 | element 3 |
| 5 | 666.872 | d5 | air |  |
| 6 | 540.538 | 1 | 1.8061 / 40.73 | element 4 |
| 7 | 18.742 | 3.863 | 1.8467 / 23.78 | element 5 |
| 8 | 61.764 | 1.82 | air |  |
| 9 | -70.462 | 1 | 1.9108 / 35.25 | element 6 |
| 10 | 236.022 | d10 | air |  |
| 11 | 30.99 | 3.429 | 1.9108 / 35.25 | element 7 |
| 12 | 193.165 | 2.826 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 34.046 | 4.825 | 1.497 / 81.61 | element 8 |
| 15 | -41.99 | 1 | 1.9037 / 31.31 | element 9 |
| 16 | 28.783 | 3.844 | air |  |
| 17 | 24.849 | 5.685 | 1.4971 / 81.56 | element 10, asphere |
| 18 | -31.596 | d18 | air | asphere |
| 19 | 148.678 | 1.153 | 1.6889 / 31.16 | element 11 |
| 20 | 208.098 | 0.7 | 1.4875 / 70.44 | element 12 |
| 21 | 26.774 | d21 | air |  |
| 22 | -60.779 | 2.637 | 1.7847 / 25.72 | element 13 |
| 23 | -29.036 | 8.194 | air |  |
| 24 | -21.554 | 1 | 1.4875 / 70.44 | element 14 |
| 25 | -220.94 | 25.76 | air |  |
| 26 | infinity | 2 | 1.5168 / 64.2 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -1.7661E-05 | -1.762E-08 | 2.8553E-11 | -5.7066E-13 |
| 18 | 0 | 8.9046E-06 | -2.6251E-08 | 8.8222E-11 | -7.6672E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | TABLE-US-00022 or the text next to it |
| f_2 | focal length | position 2 | 119.96 | mm | 0.48 | printed | TABLE-US-00022 or the text next to it |
| f_3 | focal length | position 3 | 203.54 | mm | 0.814 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
