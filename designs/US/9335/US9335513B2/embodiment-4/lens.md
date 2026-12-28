# Miniature camera lens, 7 elements, 4.61 mm, f/7

- lens: US9335513B2/embodiment-4
- source: US9335513B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.61
- f_number: 7
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
lenses". It has 7 elements and 14 aspheric surfaces. The focal length is 4.61 mm at f/7, with a half
field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1144 | 2.062 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.00361 | 1.387 | air | asphere |
| 3 | 3.447928 | 0.7 | 1.65 / 21.4 | element 2, asphere |
| 4 | 2.471691 | 0.828 | air | asphere |
| 5 | 15.88821 | 1.027 | 1.535 / 56.3 | element 3, asphere |
| 6 | -7.75702 | 0.113 | air | asphere |
| 7 | infinity | 0.106 | air | stop |
| 8 | 30.183699 | 0.751 | 1.544 / 55.9 | element 4, asphere |
| 9 | 3.686878 | 0.22 | air | asphere |
| 10 | 2.383992 | 1.191 | 1.544 / 55.9 | element 5, asphere |
| 11 | -8.966837 | 0.15 | air | asphere |
| 12 | 8.697503 | 0.6 | 1.65 / 21.4 | element 6, asphere |
| 13 | 1.934436 | 0.878 | air | asphere |
| 14 | 1.032642 | 1.487 | 1.544 / 55.9 | element 7, asphere |
| 15 | 1.566092 | 0.55 | air | asphere |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.891 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.790085 | 9.9746E-03 | 1.45115E-03 | -3.95396E-04 | 1.91805E-05 | 0 |
| 2 | -0.390841 | 1.23594E-01 | -2.68205E-02 | 2.11932E-03 | -9.92264E-05 | 0 |
| 3 | -5.24394 | 4.83278E-03 | 2.90062E-05 | 3.19915E-04 | 0 | 0 |
| 4 | -20 | -1.42084E-02 | 7.11017E-03 | 1.20479E-03 | 0 | 0 |
| 5 | -50 | -1.01915E-01 | 5.6864E-02 | 2.93392E-02 | -8.88621E-02 | 0 |
| 6 | 17.5058 | -2.8276E-01 | 4.00305E-01 | -2.0084E+00 | 3.45595E+00 | 0 |
| 8 | 50 | -2.20498E-01 | -2.87048E+00 | 2.30204E+01 | -6.25899E+01 | 0 |
| 9 | 10.569 | -3.19178E-01 | -9.95448E-02 | 1.54264E-01 | -9.90086E-02 | 0 |
| 10 | -9.02403 | -6.3924E-02 | -3.73047E-02 | -4.14431E-02 | -5.11708E-04 | 0 |
| 11 | 36.5937 | -5.73492E-02 | 1.84512E-02 | -1.16057E-02 | -2.07175E-05 | 0 |
| 12 | -40.0132 | -8.73835E-02 | -3.05189E-03 | 1.71439E-03 | 0 | 0 |
| 13 | -31.1504 | -4.29192E-02 | 1.4561E-03 | 1.73462E-04 | 0 | 0 |
| 14 | -4.38686 | -5.40488E-04 | -2.04179E-03 | 4.39949E-04 | -3.72317E-06 | -3.54629E-06 |
| 15 | -49.1761 | -2.33126E-02 | 2.742E-03 | 1.08498E-04 | -3.43193E-05 | 7.68676E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.61 | mm | 0.0184 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -29.75 | mm | 0.238 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -18.72 | mm | 0.15 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.9 | mm | 0.0792 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.8 | mm | 0.0624 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.59 | mm | 0.0287 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.97 | mm | 0.0318 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 2.81 | mm | 0.0225 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
