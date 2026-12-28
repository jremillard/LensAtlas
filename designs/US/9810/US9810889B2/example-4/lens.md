# Zoom lens, 14 elements, 17.69 to 50.95 mm, f/2.89 to 4.28

- lens: US9810889B2/example-4
- source: US9810889B2
- example: Example 4, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.69 to 50.95
- f_number: 2.89 to 4.28
- half_field_deg: 41.5 to 15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 6 aspheric surfaces. The focal length is 17.69 to 50.95 mm at f/2.89 to 4.28, with a
half field of 41.5 to 15 degrees. The table gives 3 positions.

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
| 1 | 17.69 | 2.89 | 41.5 | 0.6 | 13.43 | 3.8 | 3.3 |
| 2 | 30.02 | 3.56 | 25 | 12.5 | 6.41 | 2.14 | 12.63 |
| 3 | 50.95 | 4.28 | 15 | 25.24 | 1.43 | 1.47 | 22.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.8895 | 1.35 | 1.92286 / 18.9 | element 1 |
| 2 | 39.2609 | 6.01 | 1.804 / 46.58 | element 2 |
| 3 | 256.7253 | d3 | air |  |
| 4 | 61.462 | 1 | 1.6968 / 55.53 | element 3 |
| 5 | 11.0289 | 7 | air |  |
| 6 | -75.0344 | 1.05 | 1.6779 / 54.89 | element 4, asphere |
| 7 | 32.1704 | 0.1 | air | asphere |
| 8 | 27.1051 | 2.2 | 1.92286 / 18.9 | element 5 |
| 9 | 85.4713 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 20.8701 | 2.8 | 1.8061 / 40.73 | element 6, asphere |
| 12 | -93.1175 | 0.43 | air | asphere |
| 13 | -38.4263 | 0.7 | 1.64769 / 33.79 | element 7 |
| 14 | 16.3959 | 4.01 | 1.497 / 81.54 | element 8 |
| 15 | -16.3959 | 2.3 | air |  |
| 16 | -23.945 | 2.2 | 2.001 / 29.13 | element 9 |
| 17 | -13.9403 | 0.71 | 1.62588 / 35.7 | element 10 |
| 18 | 38.7865 | d18 | air |  |
| 19 | 25.7224 | 4 | 1.58313 / 59.38 | element 11, asphere |
| 20 | -27.871 | 3.24 | air | asphere |
| 21 | 1316.0826 | 0.8 | 1.762 / 40.1 | element 12 |
| 22 | 17.9998 | 2.76 | 1.5168 / 64.2 | element 13 |
| 23 | 52.5002 | d23 | air |  |
| 24 | 68.0585 | 3.7 | 1.755 / 52.32 | element 14 |
| 25 | -1197.8554 | 11.77 | air |  |
| 26 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 27 | infinity | 4.17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 2.4640831E-04 | -4.6532459E-04 | 9.980179E-05 | -9.2259237E-06 | -1.083554E-07 | 4.0957254E-08 | 2.8244812E-09 |
| 7 | 0 | -8.4820224E-05 | -2.8716105E-04 | 4.709552E-05 | -1.3199481E-06 | -6.0159357E-07 | 4.6193052E-09 | 7.4729236E-09 |
| 11 | 0 | 6.9504947E-05 | -1.0476109E-04 | 4.7950421E-05 | -7.4600493E-06 | -1.9842266E-06 | 8.8880919E-07 | -9.8765457E-08 |
| 12 | 0 | 1.8068877E-04 | -3.5228243E-05 | -2.9155959E-05 | 2.7174731E-05 | -6.0818261E-06 | 2.2859437E-07 | -1.7457549E-09 |
| 19 | 0 | 6.5171501E-05 | -1.1602404E-04 | 4.052578E-05 | -7.0553306E-06 | 5.7849615E-07 | -7.743137E-08 | 2.4351767E-08 |
| 20 | 0 | 4.9482744E-05 | -1.7778935E-05 | 1.2331045E-05 | -3.1868741E-06 | 1.0458084E-06 | -1.8546318E-07 | 7.6816669E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -3.1974131E-11 | -1.5066109E-11 | -1.6675773E-12 | -6.2441104E-14 | -3.9399543E-15 | -3.8066176E-16 | 1.3843763E-17 |
| 7 | 5.7904755E-10 | -1.8531924E-11 | -9.4180441E-12 | -1.0567125E-12 | -1.2568923E-14 | 9.9189344E-15 | 1.6916768E-15 |
| 11 | 3.502394E-09 | -9.8501298E-10 | -3.1131414E-12 | 2.4900325E-11 | 3.5380198E-12 | -2.5044904E-13 | -5.0462625E-14 |
| 12 | 2.1243644E-08 | -3.8251262E-10 | -5.1671466E-10 | -7.7813389E-11 | 7.442341E-12 | 6.1476856E-12 | -8.0024188E-13 |
| 19 | -2.5142394E-09 | 3.1899155E-11 | -2.5484147E-11 | 5.8414118E-12 | -9.3639327E-14 | -3.9077266E-14 | 2.183755E-15 |
| 20 | 7.0654506E-10 | 3.0988512E-10 | -4.8593685E-11 | -2.5083733E-12 | -2.2276873E-13 | 1.8416565E-13 | -1.3141527E-14 |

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
| f_1 | focal length | position 1 | 17.69 | mm | 0.0708 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 30.02 | mm | 0.12 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 50.95 | mm | 0.204 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
