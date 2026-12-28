# Miniature camera lens, 5 elements, 4.16 mm, f/2.42

- lens: US8379324B2/table-4
- source: US8379324B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.16
- f_number: 2.42
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.16 mm at f/2.42, with a half field of
34.6 degrees.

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
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.74358 | 0.651 | 1.544 / 55.9 | element 1, asphere |
| 2 | -15.5037 | 0.024 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | -19.0114 | 0.264 | 1.634 / 23.8 | element 2, asphere |
| 5 | 5.9584 | 0.528 | air | asphere |
| 6 | -2.61662 | 0.347 | 1.634 / 23.8 | element 3, asphere |
| 7 | -14.6948 | 0.292 | air | asphere |
| 8 | 7.241 | 1.062 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.07839 | 0.497 | air | asphere |
| 10 | -0.98875 | 0.345 | 1.544 / 55.9 | element 5, asphere |
| 11 | -18.4502 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.334 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.804791 | 1.5051E-02 | 3.06131E-02 | -5.40847E-02 | 5.53797E-02 | -3.36573E-02 | 5.15173E-03 | 0 |
| 2 | -1 | -6.12298E-03 | 4.82198E-02 | -5.1516E-02 | -5.85889E-02 | 1.18791E-01 | -5.35846E-02 | 0 |
| 4 | -10 | -5.50116E-02 | 1.77356E-01 | -2.83564E-01 | 2.15582E-01 | -1.07113E-01 | 8.38942E-02 | 0 |
| 5 | -1 | -8.91182E-02 | 8.72488E-02 | -1.4184E-01 | 3.06101E-02 | 3.27214E-02 | 4.06113E-03 | 0 |
| 6 | 2.99994 | -3.09675E-01 | 6.47383E-02 | -1.72737E-01 | 2.20109E-01 | -2.50722E-02 | 5.01595E-04 | 0 |
| 7 | -1 | -2.90351E-01 | 1.8676E-01 | -1.1697E-01 | 8.04911E-02 | -4.26514E-03 | -5.87485E-03 | 0 |
| 8 | -1 | -1.4297E-01 | 7.29719E-02 | 9.44155E-03 | -1.92238E-02 | 6.45602E-03 | -7.78351E-04 | 0 |
| 9 | -0.757505 | 9.22654E-02 | -3.20087E-02 | 3.61147E-02 | -1.09229E-02 | 1.20034E-03 | -3.41938E-05 | 0 |
| 10 | -1.9602 | 1.1656E-01 | -4.2471E-02 | 7.57437E-03 | -6.75179E-04 | 5.24733E-05 | -4.13325E-06 | 9.10163E-09 |
| 11 | -1 | 3.15738E-02 | -1.60778E-02 | 2.03632E-03 | 1.62791E-05 | -2.09779E-05 | -1.81226E-06 | 4.02385E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.16 | mm | 0.0166 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.92 | mm | 0.0234 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.13 | mm | 0.057 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.08 | mm | 0.0406 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.81 | mm | 0.0145 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.93 | mm | 0.0154 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
