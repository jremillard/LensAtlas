# Zoom lens, 11 elements, 1 to 2.61 mm, f/1.88 to 2.88

- lens: US11002948B2/example-4
- source: US11002948B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.61
- f_number: 1.88 to 2.88
- half_field_deg: 50 to 23.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 11 elements and 5 aspheric surfaces. The focal length is 1 to
2.61 mm at f/1.88 to 2.88, with a half field of 50 to 23.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d9 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.88 | 50 | 3.1594 | 0.7246 | 0.2609 | 0.7071 | 0.6818 |
| 2 | 1.58 | 2.31 | 37.6 | 1.6592 | 0.3623 | 0.5935 | 1.1315 | 0.669 |
| 3 | 2.61 | 2.88 | 23.6 | 0.1739 | 0.3623 | 1.3865 | 1.2724 | 0.7472 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.11606 | 0.2029 | 1.768015 / 49.24 | element 1 |
| 2 | 1.30728 | 0.86957 | air | asphere |
| 3 | 11.33976 | 0.26812 | 1.816 / 46.59 | element 2 |
| 4 | 48.35768 | 0.31884 | air |  |
| 5 | -3.47555 | 0.11594 | 1.58913 / 61.25 | element 3 |
| 6 | 7.58217 | 0.02899 | air | asphere |
| 7 | 4.69385 | 0.31159 | 2.000694 / 25.46 | element 4 |
| 8 | 54.61369 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 1.94079 | 0.50725 | 1.6935 / 53.2 | element 5, asphere |
| 11 | -5.91435 | 0.02899 | air | asphere |
| 12 | 3.05213 | 0.3913 | 1.497 / 81.73 | element 6 |
| 13 | -4.30391 | 0.08696 | 1.58144 / 40.98 | element 7 |
| 14 | 1.43515 | 0.35555 | air |  |
| 15 | 4.26684 | 0.08696 | 1.80518 / 25.45 | element 8 |
| 16 | 1.9694 | 0.47826 | 1.497 / 81.73 | element 9 |
| 17 | -2.30055 | 0 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | -38.13994 | 0.08696 | 1.622625 / 58.16 | element 10 |
| 20 | 2.69111 | d20 | air | asphere |
| 21 | 4.3237 | 0.57971 | 1.618 / 63.34 | element 11 |
| 22 | -4.40644 | d22 | air |  |
| 23 | infinity | 0.06812 | 1.5168 / 63.88 |  |
| 24 | infinity | 0.11783 | air |  |
| 25 | infinity | 0.10145 | 1.5168 / 63.88 |  |
| 26 | infinity | 0.1855 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4646 | -3.30393E-03 | -1.47607E-03 | 1.97268E-04 | 0 |
| 6 | 0 | 1.47983E-03 | 1.79167E-03 | -1.5418E-03 | 4.05243E-04 |
| 10 | 0 | -1.4881E-02 | -8.98425E-04 | 2.2661E-03 | 0 |
| 11 | 0 | 2.0548E-02 | -1.67993E-03 | 2.70593E-03 | 0 |
| 20 | 0 | 2.64926E-02 | -1.43041E-02 | 1.75362E-02 | -1.26951E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 1.13313 | mm | 0.028 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 50.0 deg, position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 1.58 | mm | 0.00632 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.10475 | mm | 0.027 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 2.61 | mm | 0.0104 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.15505 | mm | 0.0094 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
