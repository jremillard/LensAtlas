# Zoom lens, 5 elements, 6.168 to 17.098 mm, f/3.44 to 7.1

- lens: US8472125B2/example-7
- source: US8472125B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.168 to 17.098
- f_number: 3.44 to 7.1
- half_field_deg: 31.07 to 12.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Variable power optical system, imaging
device, and digital device". It has 5 elements and 6 aspheric surfaces. The focal length is 6.168 to
17.098 mm at f/3.44 to 7.1, with a half field of 31.07 to 12.01 degrees. The table gives 3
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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.168 | 3.445 | 31.068 | 6.347 | 2.177 | 0.402 |
| 2 | 10.218 | 5.013 | 20.471 | 3.585 | 0.464 | 4.877 |
| 3 | 17.098 | 7.1 | 12.007 | 0.5 | 1.29 | 7.136 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.0972 | 0.6 | 1.497 / 81.61 | element 1 |
| 2 | 14.4432 | d2 | air |  |
| 3 | 2.9945 | 1.7574 | 1.58913 / 61.24 | element 2, asphere |
| 4 | -10.6544 | 0.3 | air | asphere |
| 5 | -9.2565 | 0.978 | 1.82184 / 23.25 | element 3, asphere |
| 6 | -152.3293 | 0.8373 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | 14.3523 | 0.6 | 1.48749 / 70.44 | element 4 |
| 9 | 4.0966 | 1.45 | air |  |
| 10 | 6.2843 | 0.6 | 1.607 / 27.09 | element 5, asphere |
| 11 | 6.9666 | d11 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.11541E-03 | -2.66328E-05 | -3.54198E-05 | 1.02073E-06 |
| 4 | 0 | 2.7486E-03 | 7.8174E-05 | 2.08549E-05 | -2.0603E-06 |
| 5 | 0 | 6.28485E-03 | 6.45849E-04 | -2.30859E-05 | -6.12957E-06 |
| 6 | 0 | 1.08449E-02 | 2.00891E-03 | -3.16085E-04 | 1.37724E-04 |
| 10 | 0 | -1.44376E-02 | 1.72192E-03 | -2.16804E-04 | -5.15958E-06 |
| 11 | 0 | -1.62581E-02 | 1.57776E-03 | -1.85613E-04 | 8.87265E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.168 | mm | 0.0247 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.232 | mm | 0.006 | printed | lens table of Example 7 in text.md |
| ih_1 | image height of the chief ray, magnitude | 31.068 deg, position 1 | 3.6 | mm | 0.072 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 10.218 | mm | 0.0409 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 17.098 | mm | 0.0684 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
