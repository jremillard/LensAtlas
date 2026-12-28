# Miniature camera lens, 6 elements, 4 mm, f/2

- lens: US9235027B2/embodiment-2
- source: US9235027B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 2
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 6 elements and 12 aspheric surfaces. The focal length is 4 mm at f/2, with a half
field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.349 | air | stop |
| 2 | 1.651 | 0.557 | 1.56 / 57 | element 1, asphere |
| 3 | 6.068 | 0.094 | air | asphere |
| 4 | 2.675 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.782 | 0.433 | air | asphere |
| 6 | -47.223 | 0.607 | 1.56 / 57 | element 3, asphere |
| 7 | -3.044 | 0.258 | air | asphere |
| 8 | -0.9 | 0.341 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.26 | 0.072 | air | asphere |
| 10 | 1.61 | 0.525 | 1.54 / 55.7 | element 5, asphere |
| 11 | 2.828 | 0.722 | air | asphere |
| 12 | -3.005 | 0.357 | 1.535 / 55.7 | element 6, asphere |
| 13 | infinity | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.01478 | 4.9032E-03 | 1.9082E-02 | -2.5452E-02 | 2.8506E-02 | -5.913E-03 | 2.9778E-03 | -5.9196E-03 |
| 3 | -0.18011 | -1.0175E-01 | 2.0139E-01 | -2.1625E-01 | 1.2282E-01 | -2.6713E-02 | -5.8898E-03 | -8.6464E-03 |
| 4 | -22.245 | -7.4047E-02 | 1.3186E-01 | -1.0099E-01 | 1.3265E-02 | -1.1533E-02 | 4.891E-03 | -8.1272E-03 |
| 5 | -4.262 | -3.3117E-02 | 1.454E-01 | -7.364E-02 | 2.2921E-03 | 9.433E-03 | 3.2469E-03 | 4.3347E-03 |
| 6 | -1 | -6.595E-02 | 1.456E-02 | -5.4002E-02 | 4.5422E-02 | -7.3593E-03 | 1.6849E-02 | -6.568E-03 |
| 7 | 3.5434 | -3.6315E-02 | 5.4096E-02 | -1.1264E-01 | 1.539E-01 | -1.2971E-01 | 6.7685E-02 | -1.3784E-02 |
| 8 | -2.9319 | -3.3635E-03 | 2.2015E-02 | 7.5854E-03 | -2.4113E-03 | 1.0288E-04 | -1.9964E-04 | -7.235E-05 |
| 9 | -0.95381 | 7.4211E-02 | -9.5414E-03 | 1.394E-02 | -3.0872E-03 | -2.453E-04 | 1.5397E-05 | 0 |
| 10 | -9.4558 | 3.2637E-02 | -1.1573E-01 | 8.5548E-02 | -3.9192E-02 | 1.0096E-02 | -1.2821E-03 | 6.2221E-05 |
| 11 | -8.5296 | 2.9932E-02 | -9.5419E-02 | 6.0866E-02 | -2.2437E-02 | 5.0587E-03 | -6.4268E-04 | 3.471E-05 |
| 12 | 0.34266 | -6.1474E-03 | -5.2448E-02 | 4.3316E-02 | -1.3493E-02 | 2.1182E-03 | -1.6528E-04 | 5.043E-06 |
| 13 | -1 | -5.7897E-02 | -9.4793E-03 | 1.7843E-02 | -7.1019E-03 | 1.323E-03 | -1.1798E-04 | 4.0365E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.87 | mm | 0.031 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.18 | mm | 0.0734 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.78 | mm | 0.0462 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.73 | mm | 0.0618 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.02 | mm | 0.0482 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.62 | mm | 0.045 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
