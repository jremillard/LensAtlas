# Miniature camera lens, 5 elements, 3.675 mm, f/1.97

- lens: US9285565B2/example-1
- source: US9285565B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.675
- f_number: 1.97
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.675 mm at f/1.97, with a half field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 1.41681 | 0.635 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -11.47268 | 0.092 | air | asphere |
| 4 | -1.93472 | 0.25 | 1.6335 / 23.62 | element 2, asphere |
| 5 | -5.0497 | 0.329 | air | asphere |
| 6 | 11.23599 | 0.256 | 1.6335 / 23.62 | element 3, asphere |
| 7 | 8.62391 | 0.375 | air | asphere |
| 8 | -1.94929 | 0.526 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.06514 | 0.44 | air | asphere |
| 10 | 7.60547 | 0.36 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.26695 | 0.408 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.444 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.87105569 | 1.2429721E-02 | -5.3180321E-01 | 5.3608206E+00 | -2.167814E+01 | 4.5123982E+01 | -4.491862E+01 | 8.805049E+00 |
| 3 | 7.4749965 | 1.4583356E+00 | -2.6516591E+01 | 2.0418122E+02 | -8.3096699E+02 | 1.9033743E+03 | -2.238336E+03 | 4.2447823E+02 |
| 4 | -3.5055816 | 3.5096341E-01 | 7.2375378E-01 | -1.8117673E+00 | -9.4826795E+00 | 4.2881728E+01 | -5.1420909E+01 | -2.5723307E+01 |
| 5 | 9.000009 | 3.0597926E-01 | 7.5071172E-01 | -3.2360632E+00 | 5.341712E+00 | -3.4129099E+00 | -9.1553054E+00 | 3.4017893E+01 |
| 6 | -0.0247848 | 7.214578E-02 | -4.6739413E-01 | -3.792461E+00 | 2.6083504E+01 | -7.1024784E+01 | 9.1586424E+01 | -5.100686E+01 |
| 7 | 9.000009 | 9.5980273E-02 | -9.5039335E-01 | 2.1597449E+00 | -4.0699733E+00 | 1.8759975E+01 | -7.321956E+01 | 1.414668E+02 |
| 8 | 0.1916314 | -1.6633238E+00 | 2.6107246E+01 | -1.6371643E+02 | 5.3978047E+02 | -9.4888977E+02 | 6.5434208E+02 | 4.9216968E+02 |
| 9 | -1.24803472 | 2.6755652E-01 | -1.410685E+00 | 6.0245465E+00 | -1.4755054E+01 | 1.9289311E+01 | -1.2210429E+01 | 3.8383846E+00 |
| 10 | 4.5770328 | -2.5203159E-01 | 1.1408962E-01 | -1.8570955E-01 | 6.7226661E-01 | -9.3926217E-01 | 5.9883482E-01 | -1.6683334E-01 |
| 11 | -1.31275741 | -5.7059189E-01 | 3.7665796E-01 | 3.9887646E-01 | -8.494576E-01 | 5.9121765E-01 | -1.0332806E-01 | -1.1345221E-01 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | 1.1242997E+01 | 7.1012577E+00 | -2.3198975E+00 | -3.0771705E+01 | 3.1808884E+01 | -9.2637817E+00 |
| 3 | 2.1331416E+03 | -2.0286833E+03 | -5.9766259E+02 | 2.0648539E+03 | -1.2825339E+03 | 2.731679E+02 |
| 4 | 8.8296729E+01 | 1.2821005E-01 | -9.0661392E+01 | 2.2215523E+01 | 5.0453895E+01 | -2.5750911E+01 |
| 5 | -4.879182E+01 | 3.2584399E+01 | -1.2284536E+01 | 1.597909E+01 | -1.9249611E+01 | 7.3784642E+00 |
| 6 | 6.8931737E+01 | -2.8375369E+02 | 5.2051801E+02 | -4.804348E+02 | 2.2848196E+02 | -4.5572793E+01 |
| 7 | -1.2173839E+02 | 1.1125021E+01 | 4.2153315E+01 | 1.3092013E+00 | -2.8375519E+01 | 1.117485E+01 |
| 8 | -9.9948396E+02 | -2.6021425E+02 | 1.7976758E+03 | -1.7817193E+03 | 7.7847671E+02 | -1.3284871E+02 |
| 9 | -5.0000422E+00 | 6.6613741E+00 | -2.1909797E+00 | -1.2421215E+00 | 9.1050824E-01 | -1.4449981E-01 |
| 10 | 4.425034E-02 | -6.8895801E-02 | 6.2861001E-02 | -2.9393405E-02 | 7.2296738E-03 | -7.420329E-04 |
| 11 | 7.0823929E-02 | -2.936455E-04 | -1.3346152E-02 | 5.1493192E-03 | -7.4002343E-04 | 2.8533669E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.675 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.99 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Surface 1: the program had read the number of the example and the focal length as its radius and
  thickness. The patent prints a plane stop with the distance -0.24.
