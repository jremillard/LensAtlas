# Zoom lens, 14 elements, 17.67 to 50.91 mm, f/2.89 to 4.34

- lens: US9810889B2/example-2
- source: US9810889B2
- example: Example 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.67 to 50.91
- f_number: 2.89 to 4.34
- half_field_deg: 40.8 to 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 6 aspheric surfaces. The focal length is 17.67 to 50.91 mm at f/2.89 to 4.34, with a
half field of 40.8 to 15.2 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 17.67 | 2.89 | 40.8 | 0.6 | 14.45 | 3.83 | 3.3 |
| 2 | 30 | 3.57 | 25.1 | 12.5 | 6.73 | 2.1 | 13.06 |
| 3 | 50.91 | 4.34 | 15.2 | 26.42 | 1.39 | 1.53 | 23.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.8952 | 1.36 | 1.84666 / 23.78 | element 1 |
| 2 | 34.9997 | 6 | 1.883 / 40.76 | element 2 |
| 3 | 138.2593 | d3 | air |  |
| 4 | 48.292 | 1 | 1.755 / 52.32 | element 3 |
| 5 | 11.1007 | 7 | air |  |
| 6 | -76.614 | 1.21 | 1.62263 / 58.16 | element 4, asphere |
| 7 | 33.5305 | 0.21 | air | asphere |
| 8 | 33.418 | 2.2 | 1.92286 / 20.88 | element 5 |
| 9 | 262.4996 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 20.8021 | 2.8 | 1.8061 / 40.73 | element 6, asphere |
| 12 | -245.8073 | 0.35 | air | asphere |
| 13 | -65.9959 | 0.7 | 1.6727 / 32.1 | element 7 |
| 14 | 17.3921 | 4.01 | 1.497 / 81.54 | element 8 |
| 15 | -17.3921 | 2.3 | air |  |
| 16 | -23.7268 | 2.2 | 1.90366 / 31.32 | element 9 |
| 17 | -13.0956 | 0.71 | 1.60342 / 38.03 | element 10 |
| 18 | 38.0005 | d18 | air |  |
| 19 | 27.8897 | 4 | 1.6935 / 53.2 | element 11, asphere |
| 20 | -27.0941 | 3.8 | air | asphere |
| 21 | -102.4322 | 0.8 | 1.85026 / 32.27 | element 12 |
| 22 | 18.3339 | 2.76 | 1.51823 / 58.9 | element 13 |
| 23 | 52.5015 | d23 | air |  |
| 24 | 70.3669 | 3.7 | 1.7552 / 27.51 | element 14 |
| 25 | -137.0292 | 11.77 | air |  |
| 26 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 27 | infinity | 2.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 3.1209698E-04 | -4.6940536E-04 | 9.9178978E-05 | -9.2490073E-06 | -1.0800706E-07 | 4.0985105E-08 | 2.8252612E-09 |
| 7 | 0 | -3.0186656E-05 | -2.9760618E-04 | 4.6201075E-05 | -1.346341E-06 | -6.0278728E-07 | 4.5811363E-09 | 7.4720397E-09 |
| 11 | 0 | 6.9448914E-05 | -9.9680354E-05 | 4.799955E-05 | -7.4772477E-06 | -1.984806E-06 | 8.8879727E-07 | -9.8765654E-08 |
| 12 | 0 | 1.7482541E-04 | -2.538432E-05 | -2.9414438E-05 | 2.7157195E-05 | -6.0821019E-06 | 2.2859211E-07 | -1.7457516E-09 |
| 19 | 0 | 1.0391979E-04 | -1.2203179E-04 | 4.202528E-05 | -7.0519796E-06 | 5.7449479E-07 | -7.7607777E-08 | 2.4346968E-08 |
| 20 | 0 | 8.6515925E-05 | -2.651167E-05 | 1.3788085E-05 | -3.2448478E-06 | 1.0458471E-06 | -1.853919E-07 | 7.6845268E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -3.1958806E-11 | -1.5065868E-11 | -1.6675742E-12 | -6.2441073E-14 | -3.9399541E-15 | -3.8066176E-16 | 1.3843763E-17 |
| 7 | 5.7903094E-10 | -1.853221E-11 | -9.4180486E-12 | -1.0567126E-12 | -1.2568924E-14 | 9.9189344E-15 | 1.6916768E-15 |
| 11 | 3.5023912E-09 | -9.8501302E-10 | -3.1131419E-12 | 2.4900325E-11 | 3.5380198E-12 | -2.5044904E-13 | -5.0462625E-14 |
| 12 | 2.1243644E-08 | -3.8251259E-10 | -5.1671466E-10 | -7.7813389E-11 | 7.442341E-12 | 6.1476856E-12 | -8.0024188E-13 |
| 19 | -2.5143428E-09 | 3.1897219E-11 | -2.548418E-11 | 5.8414113E-12 | -9.3639335E-14 | -3.9077267E-14 | 2.183755E-15 |
| 20 | 7.0662041E-10 | 3.0988674E-10 | -4.8593655E-11 | -2.5083728E-12 | -2.2276872E-13 | 1.8416565E-13 | -1.3141527E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | -1.0673607E-17 | 4.7120238E-18 | 4.1399422E-19 | -6.0649421E-20 |
| 7 | 8.2930896E-17 | -1.5311859E-17 | -2.4938147E-18 | 1.9236998E-19 |
| 11 | -1.1694978E-14 | -4.3852946E-16 | 4.5807825E-16 | -2.4150453E-17 |
| 12 | -1.281927E-14 | -1.4374357E-15 | 1.2717259E-15 | -7.719794E-17 |
| 19 | 1.6122368E-17 | -6.6941192E-19 | -8.8299736E-19 | 5.9204723E-20 |
| 20 | -8.3988939E-17 | 5.2053693E-18 | 1.2975583E-18 | -4.6653616E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.67 | mm | 0.0707 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 50.91 | mm | 0.204 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
