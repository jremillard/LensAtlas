# Wide-angle lens, 7 elements, 0.79 mm, f/1.35

- lens: US11067777B2/table-47
- source: US11067777B2
- example: Table 47, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.8
- f_number: 1.35
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging system". It
has 7 elements and 14 aspheric surfaces. The focal length is 0.8 mm at f/1.35, with a half field of
75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.856 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.7409 | 0.25 | 1.54 / 55.7 | element 1, asphere |
| 2 | 0.9724 | 0.7462 | air | asphere |
| 3 | 1.7127 | 0.1348 | 1.55 / 64.1 | element 2, asphere |
| 4 | 1.5874 | 0.8067 | air | asphere |
| 5 | -3.1871 | 1.5134 | 1.67 / 20.4 | element 3, asphere |
| 6 | -3.8323 | 0.7147 | air | asphere |
| 7 | 1.9151 | 0.5341 | 1.55 / 64.1 | element 4, asphere |
| 8 | -2.7904 | 0.2781 | air | asphere |
| 9 | 3.3123 | 0.26 | 1.67 / 20.4 | element 5, asphere |
| 10 | 1.0818 | 0.0517 | air | asphere |
| 11 | 1.2554 | 0.8939 | 1.54 / 55.7 | element 6, asphere |
| 12 | -1.1655 | 0.2431 | air | asphere |
| 13 | -2.0231 | 0.25 | 1.67 / 20.4 | element 7, asphere |
| 14 | 7.9581 | 0.8233 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -6.8703 | 1.716E-03 | 1.5262E-04 | -6.7409E-06 | 1.8743E-06 | -3.565E-08 |
| 2 | -0.8584 | 2.2693E-03 | 5.683E-03 | 1.0798E-03 | 1.6469E-03 | 2.1724E-05 |
| 3 | 0.2735 | -2.9886E-02 | -1.0712E-02 | -1.3421E-03 | -2.9571E-03 | 0 |
| 4 | 0.9109 | 1.5877E-02 | -1.1268E-02 | 3.6109E-03 | -8.4881E-03 | 0 |
| 5 | 5.2247 | 4.2088E-03 | 3.7491E-03 | 7.304E-03 | 2.0876E-03 | 0 |
| 6 | -8.5561 | 3.182E-03 | 1.3259E-02 | 7.8072E-03 | 6.5239E-03 | 0 |
| 7 | 0.4571 | -1.2294E-02 | -8.2805E-03 | 0 | 0 | 0 |
| 8 | 2.5612 | -4.0834E-02 | 3.8783E-02 | -5.9181E-03 | 1.8351E-03 | 0 |
| 9 | -50.935 | -1.578E-01 | -2.2525E-03 | -2.5308E-02 | -5.0645E-02 | 0 |
| 10 | -7.9053 | -1.0665E-02 | 7.3901E-02 | -3.3886E-02 | -6.6898E-02 | 0 |
| 11 | -10.132 | -1.776E-03 | 2.0956E-02 | 9.5957E-03 | -7.2931E-02 | 0 |
| 12 | -1.8377 | -6.4669E-02 | -3.6759E-02 | 4.1141E-03 | -2.3479E-03 | 0 |
| 13 | 0.2233 | -7.8994E-02 | 2.9373E-02 | 1.4383E-02 | 2.1908E-02 | 0 |
| 14 | 0 | -1.0668E-01 | -1.2308E-02 | 5.4386E-02 | -1.5946E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8 | mm | 0.0143 | printed | Table 47 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.4 %
  short (0.789 instead of 0.8 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 0.798 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
