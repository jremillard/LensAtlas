# Miniature camera lens, 5 elements, 3.75 mm

- lens: US12529863B2/table-1
- source: US12529863B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LG INNOTEK CO., LTD. from the patent "Camera device". It has 5 elements
and 10 aspheric surfaces. The focal length is 3.75 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.198.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.737 | 0.87 | 1.5343 / 55.656 | element 1, asphere |
| 2 | 6.408 | 0.14 | air | asphere |
| 3 | 19.106 | 0.223 | 1.6714 / 19.238 | element 2, asphere |
| 4 | 4.777 | 0.18 | air | asphere |
| 5 | 3.889 | 0.32 | 1.5343 / 55.656 | element 3, asphere |
| 6 | 4.668 | 0.181 | air | asphere |
| 7 | -10.553 | 0.93 | 1.5343 / 55.656 | element 4, asphere |
| 8 | -0.939 | 0.238 | air | asphere |
| 9 | -3.675 | 0.51 | 1.5343 / 55.656 | element 5, asphere |
| 10 | 1.228 | 0.3 | air | asphere |
| 11 | infinity | 0.11 | 1.5231 / 54.49 | filter or cover glass |
| 12 | infinity | 0.769 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A10 | A12 | A14 | A16 | A18 | A20 | A22 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.145620396 | -1.133467E-02 | 5.4343409E-02 | -8.9025866E-01 | 7.714147645E+00 | -3.67999294E+01 | 9.939775715E+01 | -1.52268711E+02 | 1.234129637E+02 | -4.11214772E+01 |
| 2 | 0 | -1.179992E-01 | 4.33457783E-01 | -4.3895759E+00 | 2.076668616E+01 | -5.74543464E+01 | 9.283862194E+01 | -8.09662938E+01 | 2.948502877E+01 | 0 |
| 3 | 0 | -1.3501809E-01 | -5.709058E-02 | 6.07326615E-01 | -6.16217177E+00 | 2.563995636E+01 | -5.26254517E+01 | 5.39472389E+01 | -2.2030157E+01 | 0 |
| 4 | 0 | -1.2373895E-01 | 2.56068421E-01 | 1.9980264E-02 | -4.15458997E+00 | 1.862749118E+01 | -4.06885044E+01 | 4.971184273E+01 | -3.26425428E+01 | 9.02562275E+00 |
| 5 | 0 | -1.7920802E-01 | -6.1701149E-01 | 4.325307599E+00 | -1.33809947E+01 | 2.359724485E+01 | -2.45761773E+01 | 1.400519552E+01 | -3.34186442E+00 | 0 |
| 6 | 0 | -1.046298E-02 | -1.2059514E+00 | 3.868194588E+00 | -7.00000934E+00 | 7.998400254E+00 | -5.7381048E+00 | 2.359881015E+00 | -4.1993452E-01 | 0 |
| 7 | 0 | 1.68720148E-01 | -7.7441729E-01 | 1.098466354E+00 | -4.9866785E-01 | -3.4140694E-01 | 5.81096492E-01 | -3.2880899E-01 | 8.8489545E-02 | -9.47E-03 |
| 8 | -1.27530967 | 4.36157739E-01 | -9.0789981E-01 | 1.093987107E+00 | -8.3215988E-01 | 4.06346352E-01 | -1.0872016E-01 | 8.402728E-03 | 2.21863E-03 | -3.7875E-04 |
| 9 | 1.314250859 | 2.76795086E-01 | -1.07621764E+00 | 1.568925333E+00 | -1.3406384E+00 | 7.32594541E-01 | -2.6321165E-01 | 6.1801784E-02 | -8.77918E-03 | 5.75E-04 |
| 10 | -0.97994531 | -3.4396818E-01 | 1.95703871E-01 | -7.698649E-02 | 1.8431071E-02 | -2.12301E-03 | -9.24E-05 | 6.44E-05 | -7.94E-06 | 3.44E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 13, 14.
