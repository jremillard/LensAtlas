# Zoom lens, 14 elements, 17.51 to 50.43 mm, f/2.9 to 4.33

- lens: US9810889B2/example-3
- source: US9810889B2
- example: Example 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.51 to 50.43
- f_number: 2.9 to 4.33
- half_field_deg: 41.7 to 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 6 aspheric surfaces. The focal length is 17.51 to 50.43 mm at f/2.9 to 4.33, with a
half field of 41.7 to 15.2 degrees. The table gives 3 positions.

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
| 1 | 17.51 | 2.9 | 41.7 | 0.6 | 14.22 | 3.8 | 3.3 |
| 2 | 29.71 | 3.58 | 25.2 | 12.5 | 6.85 | 1.94 | 12.8 |
| 3 | 50.43 | 4.33 | 15.2 | 25.31 | 1.55 | 1.64 | 22.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.0223 | 1.35 | 1.92286 / 18.9 | element 1 |
| 2 | 39.0721 | 6.07 | 1.788 / 47.37 | element 2 |
| 3 | 204.5322 | d3 | air |  |
| 4 | 65.2302 | 1 | 1.72916 / 54.68 | element 3 |
| 5 | 11.1532 | 7 | air |  |
| 6 | -70.3404 | 1.19 | 1.58313 / 59.38 | element 4, asphere |
| 7 | 31.2545 | 0.1 | air | asphere |
| 8 | 29.4377 | 2.3 | 1.92286 / 20.88 | element 5 |
| 9 | 132.1819 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 20.9666 | 2.8 | 1.8061 / 40.73 | element 6, asphere |
| 12 | -164.4536 | 0.41 | air | asphere |
| 13 | -49.0804 | 0.7 | 1.68893 / 31.07 | element 7 |
| 14 | 17.4917 | 4.01 | 1.497 / 81.54 | element 8 |
| 15 | -17.4917 | 2.3 | air |  |
| 16 | -28.0681 | 2.2 | 2.001 / 29.13 | element 9 |
| 17 | -16.6319 | 0.71 | 1.58144 / 40.75 | element 10 |
| 18 | 43.8333 | d18 | air |  |
| 19 | 29.6387 | 3.85 | 1.6935 / 53.2 | element 11, asphere |
| 20 | -28.9486 | 3.8 | air | asphere |
| 21 | -105.6997 | 0.8 | 1.85026 / 32.27 | element 12 |
| 22 | 18.0034 | 2.85 | 1.51823 / 58.9 | element 13 |
| 23 | 52.5001 | d23 | air |  |
| 24 | 68.4813 | 3.7 | 1.7495 / 35.28 | element 14 |
| 25 | -142.424 | 11.77 | air |  |
| 26 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 27 | infinity | 2.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 3.1558736E-04 | -4.670425E-04 | 9.9317849E-05 | -9.2502292E-06 | -1.0848628E-07 | 4.096481E-08 | 2.8247202E-09 |
| 7 | 0 | -2.755747E-05 | -2.9070641E-04 | 4.6031344E-05 | -1.3409583E-06 | -6.0235913E-07 | 4.5962035E-09 | 7.4724056E-09 |
| 11 | 0 | 7.2185172E-05 | -9.6569219E-05 | 4.7203097E-05 | -7.462245E-06 | -1.9840543E-06 | 8.8881308E-07 | -9.8765405E-08 |
| 12 | 0 | 1.7271343E-04 | -2.3802858E-05 | -3.0352871E-05 | 2.7147506E-05 | -6.0822822E-06 | 2.2858819E-07 | -1.7458213E-09 |
| 19 | 0 | 1.0027595E-04 | -1.1493698E-04 | 4.1627367E-05 | -7.0773961E-06 | 5.7547011E-07 | -7.7540549E-08 | 2.4349107E-08 |
| 20 | 0 | 7.6435554E-05 | -2.4226964E-05 | 1.310091E-05 | -3.2252917E-06 | 1.0453779E-06 | -1.8544265E-07 | 7.6826704E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -3.1970234E-11 | -1.5066077E-11 | -1.6675777E-12 | -6.2441127E-14 | -3.9399549E-15 | -3.8066178E-16 | 1.3843763E-17 |
| 7 | 5.7903817E-10 | -1.8532085E-11 | -9.4180465E-12 | -1.0567126E-12 | -1.2568924E-14 | 9.9189344E-15 | 1.6916768E-15 |
| 11 | 3.5023946E-09 | -9.8501298E-10 | -3.1131414E-12 | 2.4900325E-11 | 3.5380198E-12 | -2.5044904E-13 | -5.0462625E-14 |
| 12 | 2.1243643E-08 | -3.8251261E-10 | -5.1671466E-10 | -7.7813389E-11 | 7.442341E-12 | 6.1476856E-12 | -8.0024188E-13 |
| 19 | -2.514292E-09 | 3.1898242E-11 | -2.5484162E-11 | 5.8414116E-12 | -9.363933E-14 | -3.9077266E-14 | 2.183755E-15 |
| 20 | 7.0657226E-10 | 3.098857E-10 | -4.8593675E-11 | -2.5083731E-12 | -2.2276873E-13 | 1.8416565E-13 | -1.3141527E-14 |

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
| f_1 | focal length | position 1 | 17.51 | mm | 0.07 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 29.71 | mm | 0.119 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 50.43 | mm | 0.202 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
