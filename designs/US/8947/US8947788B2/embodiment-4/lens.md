# Miniature camera lens, 7 elements, 3.35 mm, f/2.2

- lens: US8947788B2/embodiment-4
- source: US8947788B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.35
- f_number: 2.2
- half_field_deg: 44.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly system".
It has 7 elements and 14 aspheric surfaces. The focal length is 3.35 mm at f/2.2, with a half field
of 44.2 degrees.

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
- Half field: 44.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.2142 | 0.329 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.94345 | 0.08 | air | asphere |
| 3 | 2.46042 | 0.384 | 1.544 / 55.9 | element 2, asphere |
| 4 | 14.1212 | 0.012 | air | asphere |
| 5 | infinity | 0.163 | air | stop |
| 6 | 2.23652 | 0.24 | 1.634 / 23.8 | element 3, asphere |
| 7 | 1.82377 | 0.208 | air | asphere |
| 8 | 7.7969 | 0.773 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.30223 | 0.298 | air | asphere |
| 10 | -0.72832 | 0.288 | 1.634 / 23.8 | element 5, asphere |
| 11 | -1.1878 | 0.03 | air | asphere |
| 12 | 3.3195 | 0.7 | 1.53 / 55.8 | element 6, asphere |
| 13 | -1.26419 | 0.202 | air | asphere |
| 14 | -186.4483 | 0.424 | 1.53 / 55.8 | element 7, asphere |
| 15 | 1.00131 | 0.7 | air | asphere |
| 16 | infinity | 0.15 | 1.516 / 64.1 |  |
| 17 | infinity | 0.433 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -5.05854 | -1.23255E-02 | 7.70529E-04 | 7.09586E-03 | 8.90748E-03 | -3.11243E-03 | 0 |
| 2 | -13.8007 | -3.22732E-02 | 2.70887E-02 | -3.5033E-02 | 1.14508E-01 | 3.03482E-10 | 0 |
| 3 | -7.59254 | -3.22045E-02 | 1.30369E-01 | -3.72286E-01 | 3.27617E-01 | 3.32816E-01 | -4.27632E-01 |
| 4 | -20 | -6.86343E-02 | -3.10218E-02 | 1.15505E-01 | -2.33483E-01 | 1.09875E-01 | -4.04522E-02 |
| 6 | -7.44068 | -1.85173E-01 | 1.70456E-01 | -3.48762E-01 | 2.52156E-01 | 2.35822E-03 | -2.26124E-01 |
| 7 | -3.60919 | -1.59191E-01 | 1.16297E-01 | -1.12696E-01 | 3.50754E-02 | -2.0357E-02 | -5.77217E-03 |
| 8 | 3 | -4.46198E-02 | -1.85593E-02 | 3.58744E-02 | -2.9907E-02 | -1.76946E-02 | 1.71898E-02 |
| 9 | 0.372475 | -4.26839E-02 | -4.20463E-02 | 1.27154E-02 | -3.52235E-03 | 3.49338E-03 | 1.279E-03 |
| 10 | -1.51861 | 2.3082E-01 | -3.7931E-01 | 3.61408E-01 | -2.10044E-01 | 9.7096E-02 | -2.38381E-02 |
| 11 | -1.92807 | 8.51722E-02 | -1.15248E-01 | 1.05495E-01 | -5.642E-02 | 2.07635E-02 | -3.55857E-03 |
| 12 | -3.07221 | -1.03673E-01 | 7.00659E-02 | -2.66557E-02 | 4.01634E-03 | -3.93497E-04 | 3.11161E-05 |
| 13 | -7.43426 | 9.61676E-03 | -1.30314E-02 | 3.25775E-02 | -1.9028E-02 | 4.36138E-03 | -3.54236E-04 |
| 14 | -1 | -8.46158E-02 | 1.94713E-02 | -1.91902E-03 | 1.56851E-04 | 3.17822E-05 | -7.05826E-06 |
| 15 | -6.01722 | -4.51025E-02 | 1.11753E-02 | -2.17545E-03 | 2.2726E-04 | -1.41643E-05 | 4.96442E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.35 | mm | 0.0134 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -19.74 | mm | 0.158 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.41 | mm | 0.0433 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -20.13 | mm | 0.161 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.36 | mm | 0.0269 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.92 | mm | 0.0314 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.82 | mm | 0.0146 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -1.88 | mm | 0.015 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
