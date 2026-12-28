# Miniature camera lens, 5 elements, 4.57 mm, f/2.45

- lens: US8379324B2/table-10
- source: US8379324B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.57
- f_number: 2.45
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.57 mm at f/2.45, with a half field of
32.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.55814 | 0.757 | 1.544 / 55.9 | element 1, asphere |
| 2 | -25.7304 | 0.046 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | -22.1597 | 0.26 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.2914 | 0.458 | air | asphere |
| 6 | -5.4294 | 0.315 | 1.634 / 23.8 | element 3, asphere |
| 7 | -8.8797 | 0.444 | air | asphere |
| 8 | -6.8276 | 0.824 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.15036 | 0.506 | air | asphere |
| 10 | -1.13339 | 0.35 | 1.535 / 56.3 | element 5, asphere |
| 11 | -18.5874 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.278 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.582989 | 2.19235E-02 | 2.66709E-02 | -3.95824E-02 | 5.72844E-02 | -3.52738E-02 | 8.60352E-03 | 0 |
| 2 | -1 | 4.59412E-02 | -3.39737E-02 | 4.62463E-02 | -4.28087E-02 | 2.03949E-03 | 1.36219E-02 | 0 |
| 4 | 373.983 | 4.77999E-02 | -2.09552E-02 | -3.56539E-04 | 8.18099E-02 | -1.40835E-01 | 8.41915E-02 | 0 |
| 5 | -1 | 1.25562E-02 | -3.54047E-03 | 3.68894E-02 | -6.7963E-02 | 5.35561E-02 | 7.93322E-09 | 0 |
| 6 | -60.1011 | -2.78959E-01 | 5.08314E-02 | -1.68151E-01 | 2.03302E-02 | 8.46118E-02 | 7.90905E-09 | 0 |
| 7 | -1 | -1.91839E-01 | 6.55814E-02 | -9.40251E-02 | 6.95807E-02 | -1.09319E-02 | 1.17069E-02 | 0 |
| 8 | -2.08437 | -1.01153E-01 | 4.43497E-02 | 9.2335E-03 | -1.39739E-02 | 7.149E-03 | -2.14174E-03 | 0 |
| 9 | -0.817755 | 5.76715E-02 | -2.03799E-02 | 3.56954E-02 | -1.23582E-02 | 8.56881E-04 | 2.75189E-05 | 0 |
| 10 | -1.8698 | 1.13165E-01 | -4.25816E-02 | 7.50418E-03 | -6.76709E-04 | 5.55063E-05 | -3.13819E-06 | 5.63188E-08 |
| 11 | -1 | 1.98571E-02 | -1.43392E-02 | 2.03738E-03 | 5.61727E-06 | -2.96278E-05 | -2.40407E-06 | 8.24025E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.57 | mm | 0.0183 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.73 | mm | 0.0218 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.51 | mm | 0.0361 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -22.89 | mm | 0.183 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.42 | mm | 0.0194 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.27 | mm | 0.0182 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
