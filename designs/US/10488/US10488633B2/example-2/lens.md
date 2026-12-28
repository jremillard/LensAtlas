# Miniature camera lens, 5 elements, 6.97 mm, f/2.4

- lens: US10488633B2/example-2
- source: US10488633B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.97
- f_number: 2.4
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Nikon Corporation from the patent "Imaging lens and image capturing
device". It has 5 elements and 10 aspheric surfaces. The focal length is 6.97 mm at f/2.4, with a
half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -37.34243, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 3.64658 | 1.62431 | 1.5924 / 68.37 | element 1, asphere |
| 3 | -30.19768 | 0.14912 | air | asphere |
| 4 | -41.49215 | 0.6 | 1.6397 / 23.52 | element 2, asphere |
| 5 | 9.41985 | 0.3854 | air | asphere |
| 6 | 47.05954 | 1 | 1.535 / 55.73 | element 3, asphere |
| 7 | -181.2236 | 0.68159 | air | asphere |
| 8 | 4.51098 | 1 | 1.535 / 55.73 | element 4, asphere |
| 9 | 4.07514 | 0.83248 | air | asphere |
| 10 | 6.79073 | 1.54348 | 1.535 / 55.73 | element 5, asphere |
| 11 | 5.01645 | 0.24553 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 13 | infinity | 0.54141 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.715704E-03 | -4.360297E-04 | -2.517281E-04 | 7.146433E-05 | -1.69482E-05 | 0 |
| 3 | 0 | -6.876456E-03 | -2.528722E-03 | 1.94821E-03 | -6.0602E-04 | 5.087436E-05 | 0 |
| 4 | 0 | 4.956749E-03 | -6.990077E-04 | 1.531199E-03 | -3.432842E-04 | 0 | 0 |
| 5 | 0 | 8.354094E-03 | 1.951586E-03 | -3.58031E-04 | 2.925723E-04 | -3.10488E-05 | 0 |
| 6 | 0 | -1.134513E-02 | 1.061209E-03 | 5.873748E-05 | -2.576369E-04 | 1.052375E-04 | 0 |
| 7 | 2913.770247 | -1.874852E-02 | 3.95528E-03 | -7.931149E-04 | 7.884854E-05 | 3.139011E-06 | 0 |
| 8 | 0 | -2.583957E-02 | 3.005184E-03 | -3.268004E-04 | 5.828312E-06 | 7.226639E-07 | 0 |
| 9 | -0.955927 | -2.271887E-02 | 3.014968E-03 | -2.936523E-04 | 1.742106E-05 | -4.976262E-07 | 4.153938E-09 |
| 10 | 0 | -2.128337E-02 | 8.993966E-04 | 2.960764E-05 | -1.970782E-06 | 8.429869E-09 | -4.98564E-11 |
| 11 | 0 | -1.427516E-02 | 6.838593E-04 | -2.29853E-05 | -3.124829E-08 | 4.435736E-09 | 1.356162E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.97 | mm | 0.0279 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.2 deg | 5.5 | mm | 0.11 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, curved
  image surface.
