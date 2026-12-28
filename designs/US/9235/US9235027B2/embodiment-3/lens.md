# Miniature camera lens, 6 elements, 3.83 mm, f/1.98

- lens: US9235027B2/embodiment-3
- source: US9235027B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 1.98
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.83 mm at f/1.98, with a
half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.301 | air | stop |
| 2 | 1.744 | 0.552 | 1.55 / 56.5 | element 1, asphere |
| 3 | -30.797 | 0.034 | air | asphere |
| 4 | 2.705 | 0.249 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.382 | 0.356 | air | asphere |
| 6 | 10.917 | 0.811 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.076 | 0.244 | air | asphere |
| 8 | -0.957 | 0.3 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.309 | 0.03 | air | asphere |
| 10 | 1.863 | 0.56 | 1.535 / 55.7 | element 5, asphere |
| 11 | 6.002 | 0.58 | air | asphere |
| 12 | -2.8 | 0.33 | 1.535 / 55.7 | element 6, asphere |
| 13 | 7.304 | 0.31 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.287 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.012471 | 1.0626E-02 | 1.1386E-02 | -3.1769E-02 | 4.6249E-02 | -1.604E-02 | 2.3826E-03 | -2.887E-03 |
| 3 | -23.925 | -3.3713E-02 | 2.2789E-01 | -3.1487E-01 | 1.9647E-01 | -3.9034E-02 | -2.7248E-03 | -8.6929E-03 |
| 4 | -29.977 | -5.4545E-02 | 1.7714E-01 | -1.605E-01 | 2.2227E-02 | -6.986E-03 | 1.9573E-02 | -1.1558E-02 |
| 5 | -4.0376 | -5.1317E-02 | 1.8152E-01 | -1.0567E-01 | -1.9214E-03 | 1.4849E-02 | 8.2846E-03 | -1.7637E-03 |
| 6 | -1 | -5.3871E-02 | 3.4529E-02 | -6.9181E-02 | 6.9946E-02 | -1.0471E-02 | 2.2821E-02 | -1.6101E-02 |
| 7 | 2.3097 | -4.8779E-02 | 5.5212E-02 | -1.5288E-01 | 2.4156E-01 | -2.2763E-01 | 1.2623E-01 | -2.74E-02 |
| 8 | -3.7292 | 1.396E-02 | 1.9242E-02 | 5.735E-03 | -3.0372E-03 | 1.4568E-03 | 1.0933E-03 | -8.674E-04 |
| 9 | -1.1747 | 9.5637E-02 | -1.0437E-02 | 1.9017E-02 | -5.4765E-03 | -7.8247E-04 | 1.4187E-04 | 0 |
| 10 | -16.218 | 3.1677E-02 | -1.3835E-01 | 1.1872E-01 | -6.1655E-02 | 1.7418E-02 | -2.4339E-03 | 1.3175E-04 |
| 11 | -0.21825 | 2.5805E-02 | -1.2044E-01 | 8.6616E-02 | -3.5345E-02 | 8.7053E-03 | -1.2189E-03 | 7.3565E-05 |
| 12 | 0.47677 | -1.3284E-02 | -6.7111E-02 | 6.1454E-02 | -2.1059E-02 | 3.6592E-03 | -3.1494E-04 | 1.0517E-05 |
| 13 | 2.3516 | -8.2708E-02 | -9.9192E-03 | 2.5314E-02 | -1.1139E-02 | 2.2758E-03 | -2.25E-04 | 8.6751E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.77 | mm | 0.0382 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.56 | mm | 0.0445 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.32 | mm | 0.0666 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.82 | mm | 0.0386 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.74 | mm | 0.0299 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
