# Miniature camera lens, 5 elements, 3.9 mm, f/2.08

- lens: US10429616B2/example-6
- source: US10429616B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.08
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.9 mm at f/2.08, with a half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2525 | air | stop |
| 2 | 1.55094 | 0.61911 | 1.544 / 55.86 | element 1, asphere |
| 3 | 31.47724 | 0.023 | air | asphere |
| 4 | 13.90587 | 0.24 | 1.65 / 21.54 | element 2, asphere |
| 5 | 3.06875 | 0.37703 | air | asphere |
| 6 | 39.48103 | 0.4424 | 1.535 / 55.66 | element 3, asphere |
| 7 | -200 | 0.42408 | air | asphere |
| 8 | -26.43857 | 0.69375 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.17965 | 0.20959 | air | asphere |
| 10 | -2.86274 | 0.525 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.51311 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3863 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.004551814 | 1.163852E-02 | -7.205089E-02 | 1.221111E-01 | -9.37366E-02 | 0 | 0 | 0 |
| 3 | 0 | -1.690376E-01 | 5.894191E-01 | -8.2606E-01 | 3.463443E-01 | 0 | 0 | 0 |
| 4 | 0 | -1.536986E-01 | 6.706061E-01 | -8.672882E-01 | 3.311791E-01 | 4.549225E-02 | 0 | 0 |
| 5 | -2.977431 | 2.133798E-02 | 1.259507E-01 | 4.304131E-02 | -2.196317E-01 | 1.741218E-01 | 0 | 0 |
| 6 | 0 | -1.385817E-01 | 2.076564E-02 | 2.921734E-02 | -1.111677E-01 | 1.166781E-01 | 0 | 0 |
| 7 | 0 | -1.088849E-01 | -5.781347E-02 | 1.045777E-01 | -1.204996E-01 | 6.144469E-02 | 0 | 0 |
| 8 | 0 | 5.419926E-03 | -1.0949E-01 | 1.379961E-01 | -1.31042E-01 | 6.618553E-02 | -1.812554E-02 | 2.40629E-03 |
| 9 | -4.702861 | -5.816745E-02 | 3.407963E-03 | 4.975721E-02 | -4.380366E-02 | 1.891058E-02 | -4.245194E-03 | 3.81016E-04 |
| 10 | 0 | -1.203187E-01 | 5.697847E-02 | 7.028175E-04 | -3.938325E-03 | 7.243201E-04 | -3.817594E-05 | -4.018426E-07 |
| 11 | -11.43394 | -8.693692E-02 | 4.321121E-02 | -1.657845E-02 | 4.169528E-03 | -6.674981E-04 | 6.031307E-05 | -2.281015E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.5 deg | 3.26 | mm | 0.0652 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
