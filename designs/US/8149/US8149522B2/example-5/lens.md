# Zoom lens, 11 elements, 5.03145 to 48.55455 mm, f/3.2977 to 6

- lens: US8149522B2/example-5
- source: US8149522B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.03145 to 48.55455
- f_number: 3.2977 to 6
- half_field_deg: 39.5 to 4.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 11 elements and 10 aspheric surfaces. The focal
length is 5.03145 to 48.55455 mm at f/3.2977 to 6, with a half field of 39.5 to 4.4 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.03145 | 3.2977 | 39.5 | 0.3 | 15.15265 | 2.14592 | 4.87239 |
| 2 | 15.58693 | 5.1712 | 13.2 | 9.31116 | 8.06604 | 11.832 | 3.6798 |
| 3 | 48.55455 | 6 | 4.4 | 18.89949 | 1.60189 | 15.37393 | 2.98258 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.1823 | 4 | 1.72916 / 54.68 | element 1 |
| 2 | -30.0672 | 0.2 | 1.5254 / 51.81 | element 2 |
| 3 | -27.191 | 0.1 | 1.63387 / 23.38 | element 3, asphere |
| 4 | -189.2244 | d4 | air | asphere |
| 5 | 106.0775 | 0.8 | 1.85135 / 40.1 | element 4, asphere |
| 6 | 6.6325 | 2.7747 | air | asphere |
| 7 | -85.5588 | 1.7176 | 1.94595 / 17.98 | element 5 |
| 8 | -12.708 | 0.5 | 1.63419 / 23.39 | element 6 |
| 9 | -12.388 | 0.7 | 1.7432 / 49.34 | element 7, asphere |
| 10 | 52.0855 | d10 | air | asphere |
| 11 | infinity | 0 | air | stop |
| 12 | 4.4523 | 2.4809 | 1.59201 / 67.02 | element 8, asphere |
| 13 | -32.3767 | 0.101 | air | asphere |
| 14 | 7.979 | 1.473 | 1.497 / 81.54 | element 9 |
| 15 | -9.9862 | 0.42 | 1.62004 / 36.26 | element 10 |
| 16 | 3.413 | d16 | air |  |
| 17 | 22.1548 | 2.326 | 1.53071 / 55.69 | element 11, asphere |
| 18 | -13.4393 | d18 | air | asphere |
| 19 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.2099 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -0.0019 | 6.6587E-05 | -1.4631E-07 | -7.0727E-10 | 0 | 0 | 0 |
| 4 | 0 | 1.9735E-05 | 7.2638E-09 | -6.1037E-10 | 5.8071E-12 | -3.1435E-14 | 0 |
| 5 | 0 | -1.3722E-04 | -6.9646E-07 | 2.6011E-08 | -1.7846E-10 | 0 | 0 |
| 6 | 0 | 3.442E-05 | 5.1962E-07 | 1.015E-07 | -1.7486E-08 | 0 | 0 |
| 9 | 0 | 3.8937E-05 | 4.5643E-06 | -6.1898E-07 | 0 | 0 | 0 |
| 10 | 0 | -3.3805E-04 | -6.0043E-06 | 3.722E-07 | -8.3222E-09 | 1.7372E-10 | 0 |
| 12 | 0 | -4.0524E-04 | 2.8173E-04 | -1.0638E-04 | 2.0319E-05 | -1.3076E-06 | 0 |
| 13 | 0 | 1.4922E-03 | 5.4981E-04 | -2.4848E-04 | 6.0864E-05 | -4.9867E-06 | 0 |
| 17 | 0 | -5.4259E-05 | 1.4335E-06 | 0 | 0 | 1.5648E-10 | 0 |
| 18 | 0 | 0 | 0 | 0 | 3.163E-09 | 0 | 1.2162E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.03145 | mm | 0.0201 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.20986 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.5 deg, position 1 | 3.83 | mm | 0.0766 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 15.58693 | mm | 0.0623 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.24795 | mm | 0.00779 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 48.55455 | mm | 0.194 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 3.69801). The
  patent means something else, or the number was misread.
