# Zoom lens, 9 elements, 6.04972 to 17.99216 mm, f/2.8 to 3.9842

- lens: US6850373B2/example-2
- source: US6850373B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.04972 to 17.99216
- f_number: 2.8 to 3.9842
- half_field_deg: 33.1 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens, and electronic imaging system using
the same". It has 9 elements and 3 aspheric surfaces. The focal length is 6.04972 to 17.99216 mm at
f/2.8 to 3.9842, with a half field of 33.1 to 11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d11 | d12 | d14 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.04972 | 2.8 | 33.1 | 11.57476 | 0.95647 | 1.4345 | 4.15447 | 6.27292 | 0.9602 |
| 2 | 10.3853 | 3.484 | 19.1 | 7.09532 | 5.43485 | 6.00801 | 2.21894 | 3.63457 | 0.9602 |
| 3 | 17.99216 | 3.9842 | 11 | 0.95447 | 11.57823 | 9.90933 | 0.97868 | 0.97395 | 0.9602 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.3203 | 1.1 | 1.7432 / 49.34 | element 1 |
| 2 | 11.8037 | 2.5 | air |  |
| 3 | infinity | 12.5 | 1.8061 / 40.92 |  |
| 4 | infinity | 0.4 | air |  |
| 5 | 16.2211 | 1.2 | 1.7433 / 49.33 | element 2 |
| 6 | 9.0671 | 0.4611 | air | asphere |
| 7 | 14.4963 | 1.82 | 1.84666 / 23.78 | element 3 |
| 8 | 26.0382 | d8 | air |  |
| 9 | 14.0677 | 3.5782 | 1.6935 / 53.2 | element 4, asphere |
| 10 | -10.0812 | 0.7 | 1.84666 / 23.78 | element 5 |
| 11 | -23.3575 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -8.5467 | 0.7 | 1.497 / 81.54 | element 6 |
| 14 | 15.2744 | d14 | air |  |
| 15 | -14210 | 2.8906 | 1.58913 / 61.28 | element 7 |
| 16 | -7.2797 | 0.1 | air | asphere |
| 17 | 7.8321 | 3.7517 | 1.48749 / 70.23 | element 8 |
| 18 | -27.9866 | 0.7 | 1.84666 / 23.78 | element 9 |
| 19 | 19.9907 | d19 | air |  |
| 20 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 21 | infinity | 0.8 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.4385E-04 | -1.5962E-06 | 3.4139E-08 | -8.3837E-10 |
| 9 | 0 | -5.6504E-05 | 7.1962E-08 | 5.951E-09 | 0 |
| 16 | 0 | 2.2972E-04 | 3.0217E-06 | -1.0499E-07 | 5.783E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.04972 | mm | 0.0242 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 10.3853 | mm | 0.0415 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 17.99216 | mm | 0.072 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the angles under "2ω", but they are half angles: with the printed picture
  diagonal of 7.3 mm the half field at the shortest focal length is 31 degrees.
- r16 is printed as 7.2797. With -7.2797 the three focal lengths and image distances of the patent
  come out exactly, so the minus sign is taken as lost in print.
