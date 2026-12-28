# Zoom lens, 5 elements, 7.38 to 20.88 mm, f/4.15 to 6.71

- lens: US8917454B2/example-2
- source: US8917454B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.38 to 20.88
- f_number: 4.15 to 6.71
- half_field_deg: 31.27 to 11.11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 5
elements and 8 aspheric surfaces. The focal length is 7.38 to 20.88 mm at f/4.15 to 6.71, with a
half field of 31.27 to 11.11 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 7.38 | 4.15 | 31.27 | 15.84 | 7.96 |
| 2 | 20.88 | 6.71 | 11.105 | 1.64 | 21.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.1723 | 1.5 | 1.53389 / 56 | element 1, asphere |
| 2 | 5.6 | 2.55 | air | asphere |
| 3 | 12.8834 | 2 | 1.63355 / 23.6 | element 2 |
| 4 | 27.2216 | d4 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 6.4362 | 2.8 | 1.53389 / 56 | element 3, asphere |
| 7 | -13.9341 | 0.1 | air |  |
| 8 | -20.4829 | 1.5 | 1.63355 / 23.6 | element 4, asphere |
| 9 | 19.5276 | 2.89 | air | asphere |
| 10 | -36.9597 | 1.3 | 1.53389 / 56 | element 5, asphere |
| 11 | -13.2374 | d11 | air | asphere |
| 12 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 13 | infinity | 5.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.3339294 | 2.5107278E-03 | -3.6268458E-04 | 1.2116937E-04 | 2.6557626E-05 | -1.2974093E-05 | -1.5646287E-06 | 6.9574088E-07 |
| 2 | -0.7049539 | 1.0759732E-03 | 2.0269487E-03 | -9.3407823E-04 | 4.1157299E-04 | -6.4819695E-05 | -2.2852046E-06 | 6.9574462E-07 |
| 4 | -0.8190069 | 2.0720108E-04 | -8.546598E-04 | 3.8595986E-04 | -1.2466395E-04 | 4.7550974E-06 | 3.8952897E-06 | -2.7400221E-07 |
| 6 | -6.2520007 | -7.4536474E-04 | 3.8433786E-03 | -1.3119434E-03 | 2.7815655E-04 | 3.6053899E-05 | -7.653128E-06 | -1.2136056E-05 |
| 8 | -6.6043743 | 3.4600106E-03 | -4.8935727E-04 | 1.1759613E-03 | -4.0586198E-04 | -1.3281129E-04 | 1.4338953E-05 | 3.5840287E-05 |
| 9 | -1.5555402 | 3.4788651E-03 | 1.7012768E-03 | 4.4636169E-04 | -5.0187279E-04 | -3.8004709E-05 | 3.2438577E-05 | 1.7720453E-05 |
| 10 | -9.4990841 | 3.5272674E-03 | 1.2313817E-04 | -2.3282924E-04 | -1.5781765E-05 | -1.5071274E-05 | -3.3652124E-06 | -4.8960441E-06 |
| 11 | -2.9855906 | 3.4017878E-03 | -9.0232225E-04 | 1.6516071E-04 | 9.0857612E-06 | -2.2665629E-05 | -8.560438E-06 | 5.2633004E-07 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 1.9236761E-08 | -1.8182643E-08 | 1.246809E-09 |
| 2 | 7.3489816E-08 | 1.6887523E-08 | -4.6889814E-09 |
| 4 | -4.7370666E-08 | -8.6512233E-09 | 1.9721267E-09 |
| 6 | 2.7897433E-06 | 0 | 0 |
| 8 | -7.6399851E-06 | 0 | 0 |
| 9 | -4.1672083E-06 | 0 | 0 |
| 10 | 3.9463872E-06 | 0 | 0 |
| 11 | 1.7768476E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.38 | mm | 0.0295 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 20.88 | mm | 0.0835 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
