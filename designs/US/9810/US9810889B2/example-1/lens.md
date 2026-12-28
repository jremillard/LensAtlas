# Zoom lens, 14 elements, 18.56 to 53.46 mm, f/2.89 to 4.13

- lens: US9810889B2/example-1
- source: US9810889B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.56 to 53.46
- f_number: 2.89 to 4.13
- half_field_deg: 39.7 to 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 14
elements and 6 aspheric surfaces. The focal length is 18.56 to 53.46 mm at f/2.89 to 4.13, with a
half field of 39.7 to 14.3 degrees. The table gives 3 positions.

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
| 1 | 18.56 | 2.89 | 39.7 | 0.6 | 13.8 | 3.82 | 3.3 |
| 2 | 31.5 | 3.52 | 23.8 | 12.5 | 6.91 | 1.98 | 12.03 |
| 3 | 53.46 | 4.13 | 14.3 | 25.01 | 1.58 | 1.52 | 20.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.5416 | 1.35 | 1.92286 / 18.9 | element 1 |
| 2 | 35.07 | 6.59 | 1.83481 / 42.73 | element 2 |
| 3 | 209.5025 | d3 | air |  |
| 4 | 125.0732 | 1 | 1.62041 / 60.29 | element 3 |
| 5 | 10.6516 | 7 | air |  |
| 6 | -135.8461 | 1.05 | 1.69098 / 52.95 | element 4, asphere |
| 7 | 35.9134 | 0.1 | air | asphere |
| 8 | 28.4414 | 2.2 | 1.92286 / 18.9 | element 5 |
| 9 | 82.7316 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 20.0172 | 2.8 | 1.80348 / 40.44 | element 6, asphere |
| 12 | -112.9886 | 0.41 | air | asphere |
| 13 | -46.0437 | 0.7 | 1.6727 / 32.1 | element 7 |
| 14 | 16.782 | 4.01 | 1.497 / 81.54 | element 8 |
| 15 | -16.782 | 2.3 | air |  |
| 16 | -25.3157 | 2.2 | 1.883 / 40.76 | element 9 |
| 17 | -12.684 | 0.71 | 1.6393 / 44.87 | element 10 |
| 18 | 37.9929 | d18 | air |  |
| 19 | 26.9327 | 4 | 1.69098 / 52.95 | element 11, asphere |
| 20 | -29.4415 | 3.8 | air | asphere |
| 21 | -143.2379 | 0.8 | 1.834 / 37.16 | element 12 |
| 22 | 17.989 | 2.92 | 1.48749 / 70.23 | element 13 |
| 23 | 52.455 | d23 | air |  |
| 24 | 56.9749 | 3.7 | 1.762 / 40.1 | element 14 |
| 25 | -260.0272 | 11.83 | air |  |
| 26 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 27 | infinity | 2.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 2.8680435E-04 | -3.96069E-04 | 9.6790033E-05 | -1.0299938E-05 | -4.7183893E-08 | 4.883062E-08 | 2.8165954E-09 |
| 7 | 0 | 1.4710535E-05 | -2.5234353E-04 | 4.6561754E-05 | -1.8863447E-06 | -6.6117816E-07 | 8.2982647E-09 | 8.5750395E-09 |
| 11 | 0 | 7.3438711E-05 | -9.4826486E-05 | 4.8179429E-05 | -8.0733758E-06 | -1.8747216E-06 | 9.2289795E-07 | -1.0322294E-07 |
| 12 | 0 | 1.535052E-04 | -1.123451E-05 | -2.7955827E-05 | 2.5344483E-05 | -5.7895894E-06 | 2.7149949E-07 | -7.7087474E-09 |
| 19 | 0 | 1.2573913E-04 | -1.3483498E-04 | 4.5494707E-05 | -7.5505829E-06 | 5.5708415E-07 | -7.0799306E-08 | 2.4324572E-08 |
| 20 | 0 | 1.1028933E-04 | -4.2533206E-05 | 1.829678E-05 | -4.0469416E-06 | 1.1053299E-06 | -1.8753429E-07 | 7.5019091E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -7.8456146E-11 | -1.9153122E-11 | -1.6490387E-12 | -2.8876807E-14 | -3.170283E-15 | -7.1431744E-16 | -4.2397046E-17 |
| 7 | 6.6105996E-10 | -2.5092683E-11 | -1.1264706E-11 | -1.2106212E-12 | -1.1330751E-14 | 1.2237835E-14 | 1.9833659E-15 |
| 11 | 2.4327727E-09 | -9.9236793E-10 | 1.2442535E-11 | 3.1439069E-11 | 3.7267059E-12 | -3.3950388E-13 | -7.3787814E-14 |
| 12 | 1.9673684E-08 | -3.2960969E-10 | -4.97958E-10 | -7.1976033E-11 | 7.4278993E-12 | 6.0588979E-12 | -8.0903072E-13 |
| 19 | -2.5318801E-09 | 3.116356E-11 | -2.5903722E-11 | 5.8337715E-12 | -9.3756335E-14 | -3.8335644E-14 | 2.229514E-15 |
| 20 | 7.7102039E-10 | 3.052852E-10 | -4.8459994E-11 | -2.5038094E-12 | -2.2579873E-13 | 1.8387367E-13 | -1.3190284E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | -1.1404544E-17 | 5.7084738E-18 | 5.491133E-19 | -7.6120916E-20 |
| 7 | 9.1340677E-17 | -1.8548064E-17 | -3.0052754E-18 | 2.3872349E-19 |
| 11 | -1.5506159E-14 | 1.7800306E-16 | 6.1454204E-16 | -4.131458E-17 |
| 12 | -1.577463E-14 | -1.1585061E-15 | 1.3703794E-15 | -8.5615323E-17 |
| 19 | 2.0027372E-17 | -1.9289346E-18 | -9.9096954E-19 | 6.9998913E-20 |
| 20 | -8.0764066E-17 | 6.5915836E-18 | 1.4602602E-18 | -3.2280458E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.56 | mm | 0.0742 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 31.5 | mm | 0.126 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 53.46 | mm | 0.214 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
