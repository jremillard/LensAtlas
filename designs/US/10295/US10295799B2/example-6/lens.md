# Miniature camera lens, 4 elements, 6.65 mm, f/1.8

- lens: US10295799B2/example-6
- source: US10295799B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.65
- f_number: 1.8
- half_field_deg: 24.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent
"Imaging lens and imaging apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is
6.65 mm at f/1.8, with a half field of 24.9 degrees.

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
- Half field: 24.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.8883 | 2.5 | 1.90366 / 31.31 | element 1 |
| 2 | infinity | 0.4 | air |  |
| 3 | -4.7934 | 0.6 | 1.6336 / 23.61 | element 2, asphere |
| 4 | 4.8842 | 0.3 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | -4.0654 | 1.0847 | 1.53114 / 55.44 | element 3, asphere |
| 7 | -3.5571 | 0.1 | air | asphere |
| 8 | 2.8428 | 1.5 | 1.53114 / 55.44 | element 4, asphere |
| 9 | infinity | 1 | air | asphere |
| 10 | infinity | 1 | 1.5168 / 64.2 |  |
| 11 | infinity | 3.0169 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.2741981E-03 | 1.3529127E-03 | 1.8968717E-03 | -2.9727994E-04 | -8.6087094E-05 | -1.1924552E-05 | 0 |
| 4 | -1 | 1.0363246E-02 | -4.2958679E-02 | 8.9917684E-02 | -1.0186628E-01 | 5.8271027E-02 | -1.3650699E-02 | 0 |
| 6 | -1 | -2.0290643E-02 | 5.6383804E-02 | -1.5294028E-01 | 1.3989793E-01 | -6.578409E-02 | 8.6822728E-03 | 6.7583597E-04 |
| 7 | -1 | -6.409094E-02 | -1.5552672E-02 | 1.540808E-02 | 1.0484717E-02 | -1.4232545E-02 | 3.3420979E-03 | 6.3105614E-05 |
| 8 | 0.1600226 | -5.594452E-02 | -3.3923999E-02 | 5.6101438E-02 | -2.2907571E-02 | 1.4616388E-03 | 4.5518817E-04 | 1.1665155E-04 |
| 9 | -4573941.2 | -5.0522736E-03 | 6.1529074E-03 | -8.5663621E-03 | -8.0641406E-04 | 3.3777702E-03 | 1.111867E-04 | -3.592334E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 5.9140756E-04 | 2.3209329E-04 | -4.233163E-05 | -7.9657584E-05 | -6.5361567E-05 | -4.6182607E-05 | -6.5316655E-06 |
| 7 | 1.7407024E-05 | -8.6609095E-06 | -1.0407157E-05 | -5.6933173E-06 | -2.3887663E-06 | -3.1981948E-08 | -2.7322915E-07 |
| 8 | 1.4234879E-05 | -1.8514272E-05 | 0 | 0 | 0 | 0 | 0 |
| 9 | -2.7573286E-04 | 1.2983771E-04 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 6 | 2.3046565E-06 | 7.6475159E-06 | 4.4187022E-06 | -1.6771773E-06 |
| 7 | 4.2510094E-07 | 1.8188022E-07 | 7.1692034E-08 | -5.2825637E-08 |
| 8 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.65 | mm | 0.0266 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
