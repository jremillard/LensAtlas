# Miniature camera lens, 6 elements, 1 mm, f/1.7

- lens: US8830591B2/example-6
- source: US8830591B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Projection lens and projection
display apparatus". It has 6 elements and 7 aspheric surfaces. The focal length is 1 mm at f/1.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 107.711 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.432 | 0.106 | 1.53389 / 56 | element 1, asphere |
| 2 | 0.528 | 0.2847 | air | asphere |
| 3 | 0.9984 | 0.2633 | 1.58312 / 30.2 | element 2, asphere |
| 4 | -2.7953 | 0.48 | air | asphere |
| 5 | -4.7972 | 0.3142 | 1.83501 / 44.5 | element 3 |
| 6 | -0.9401 | 0.0424 | air |  |
| 7 | -0.9817 | 0.106 | 1.82271 / 23.9 | element 4 |
| 8 | 3.689 | 0.0424 | air |  |
| 9 | 1.8863 | 0.4898 | 1.53389 / 56 | element 5, asphere |
| 10 | -0.8502 | 1.6962 | air | asphere |
| 11 | 1.4967 | 0.4241 | 1.53114 / 55.4 | element 6, asphere |
| 12 | infinity | 0.0424 | air |  |
| 13 | infinity | 0.1484 | 1.52308 / 58.6 |  |
| 14 | infinity | -0.003187 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.3206E-01 | 3.0753E-02 | -5.0061E-01 | 3.1247E-01 | 4.6334E-01 | 5.8156E-01 | 2.6439E-01 |
| 2 | -1 | 1.2406E-01 | -3.6044E-01 | -5.7254E-01 | -1.5116E+00 | 1.162E+00 | 2.266E+00 | 1.3792E+00 |
| 3 | -1 | -2.9339E-03 | 1.8753E-01 | 3.0068E-01 | -3.8426E-01 | 2.4451E-01 | 3.9222E-01 | -5.9686E-01 |
| 4 | -1 | -3.8254E-02 | 7.0447E-01 | 3.3887E-02 | -2.2136E-01 | 9.0904E-01 | 2.6638E+00 | 1.9889E+00 |
| 9 | -1 | -6.4998E-02 | 2.2922E-01 | -7.524E-01 | 3.3056E-01 | 8.6944E-01 | -1.4172E-01 | -1.0441E+00 |
| 10 | -1 | 2.3412E-02 | -2.5927E-01 | 7.653E-01 | -1.0116E+00 | 1.9895E-01 | 4.462E-02 | 4.7774E-02 |
| 11 | -1.25398 | 0 | -3.3756E-02 | 0 | 0 | 0 | 0 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -2.2947E-01 | -1.3865E+00 | -1.5463E+00 | 5.4281E-03 | 8.827E-01 | -2.1635E-01 | 1.2682E+00 |
| 2 | 2.3638E-04 | -7.7699E-01 | -2.0837E+00 | -1.885E+00 | -2.1697E+00 | -1.5354E+00 | -1.2963E-01 |
| 3 | -8.9912E-01 | -2.0618E+00 | -1.0414E+00 | -9.5783E-01 | 5.9621E-01 | 1.1103E+00 | 3.2552E+00 |
| 4 | -2.0771E+00 | -3.9098E+00 | -4.6206E+00 | -3.6804E+00 | -2.4795E+00 | -7.0436E-01 | 1.2268E+00 |
| 9 | -1.0649E+00 | 1.2708E-01 | 1.7854E+00 | 1.8824E+00 | 1.5573E+00 | 1.3351E+00 | -6.0261E-02 |
| 10 | -2.3448E-01 | 5.1079E-01 | 6.8805E-01 | 8.7346E-01 | 5.5944E-01 | -2.4756E-02 | -1.4744E+00 |
| 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | -3.2188E+00 | -8.6569E-01 | 5.3779E+00 | 1.863E+00 |
| 2 | 1.8619E+00 | -5.0636E-01 | 6.1544E+00 | -1.0695E+00 |
| 3 | 2.8098E+00 | 2.4917E+00 | 5.1348E-01 | -4.6167E+00 |
| 4 | 3.235E+00 | 4.5047E+00 | 4.8395E+00 | 5.2234E+00 |
| 9 | -1.2463E+00 | -3.8005E+00 | -4.407E+00 | 1.1493E+00 |
| 10 | -1.0095E+00 | -8.4202E-01 | 1.4651E-01 | 2.1899E+00 |
| 11 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Image height 0.584 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
