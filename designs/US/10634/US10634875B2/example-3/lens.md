# Miniature camera lens, 6 elements, 3.9 mm, f/2.25

- lens: US10634875B2/example-3
- source: US10634875B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.25
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SHARP KABUSHIKI KAISHA from the patent "Imaging lens". It has 6 elements
and 11 aspheric surfaces. The focal length is 3.9 mm at f/2.25, with a half field of 43.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2264 | air | stop |
| 2 | 1.5449 | 0.5 | 1.5443 / 55.86 | element 1, asphere |
| 3 | 5.2851 | 0.1002 | air | asphere |
| 4 | 7.0228 | 0.22 | 1.6503 / 21.54 | element 2, asphere |
| 5 | 3.0865 | 0.2411 | air | asphere |
| 6 | 6.3163 | 0.3115 | 1.5348 / 55.66 | element 3, asphere |
| 7 | 137.6029 | 0.5255 | air | asphere |
| 8 | -2.5443 | 0.4746 | 1.5443 / 55.86 | element 4, asphere |
| 9 | -1.105 | 0.0692 | air | asphere |
| 10 | 6.8282 | 0.54 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 1.2812 | 0.387 | air | asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.7062 | air |  |
| 14 | -5.8403 | 0.395 | 1.5348 / 55.66 | element 6, asphere |
| 15 | infinity | 0.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.9466764 | 1.953429E-02 | 2.120212E-02 | -6.474466E-02 | 7.315102E-02 | -6.475378E-02 | 0 | 0 |
| 3 | 0 | -1.689127E-01 | 1.463925E-01 | -2.879325E-03 | -1.933114E-01 | 1.118589E-01 | 0 | 0 |
| 4 | 0 | -2.602519E-01 | 4.018207E-01 | 1.609778E-01 | -1.060481E+00 | 1.167969E+00 | -4.300008E-01 | 0 |
| 5 | 0 | -1.739723E-01 | 4.626839E-01 | -3.62188E-01 | 2.565173E-01 | -2.403918E-01 | 1.388178E-01 | 0 |
| 6 | 0 | -1.747485E-01 | 2.973099E-01 | -1.222168E+00 | 3.165587E+00 | -4.818489E+00 | 4.019962E+00 | -1.35713E+00 |
| 7 | 0 | -1.37594E-01 | 4.17052E-01 | -1.776703E+00 | 3.842274E+00 | -4.648532E+00 | 2.953362E+00 | -7.412296E-01 |
| 8 | 1.164757 | 1.412364E-02 | 2.419513E-01 | -6.645284E-01 | 8.262092E-01 | -5.844667E-01 | 2.183089E-01 | -3.240118E-02 |
| 9 | -4.271132 | -1.552894E-02 | 7.392099E-02 | -1.749808E-01 | 1.733064E-01 | -7.984353E-02 | 1.742246E-02 | -1.469344E-03 |
| 10 | 0 | -2.588333E-02 | -9.798219E-02 | 7.33035E-02 | -2.354904E-02 | 4.036259E-03 | -3.624041E-04 | 1.347021E-05 |
| 11 | -7.212934 | -4.583988E-02 | 5.528229E-03 | 6.578103E-04 | -5.152735E-04 | 1.04323E-04 | -1.034742E-05 | 4.419441E-07 |
| 14 | 0 | 1.748333E-02 | -9.227672E-04 | -8.346137E-05 | 1.452021E-05 | -7.321519E-07 | 1.090017E-08 | 1.256415E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.5 deg | 3.74 | mm | 0.0748 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
