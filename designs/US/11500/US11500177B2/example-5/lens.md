# Miniature camera lens, 5 elements, 7.48 mm, f/2.4

- lens: US11500177B2/example-5
- source: US11500177B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.48
- f_number: 2.4
- half_field_deg: 15.0
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 7.48 mm at f/2.4, with a half field of 15.0
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7869 | air | stop |
| 2 | 1.7655 | 1.15 | 1.544 / 55.93 | element 1, asphere |
| 3 | -12.8478 | 0.202 | air | asphere |
| 4 | 7.3961 | 0.4534 | 1.671 / 19.24 | element 2, asphere |
| 5 | 1.9439 | 0.4554 | air | asphere |
| 6 | -126.1565 | 0.3033 | 1.544 / 55.93 | element 3, asphere |
| 7 | 4.2920 | 1.9528 | air | asphere |
| 8 | -5.1089 | 0.5846 | 1.671 / 19.24 | element 4, asphere |
| 9 | -2.9453 | 0.0578 | air | asphere |
| 10 | -2.5166 | 0.39 | 1.544 / 55.93 | element 5, asphere |
| 11 | -3.9438 | 0.1301 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.6108 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.7414701 | -3.058408E-02 | 1.973165E-01 | -4.358094E-01 | 5.821343E-01 | -4.898534E-01 | 2.628277E-01 | -8.720495E-02 | 1.630582E-02 | -1.311051E-03 |
| 3 | -43.42805 | 4.031844E-02 | 9.749123E-02 | -6.225348E-01 | 1.348525E+00 | -1.593631E+00 | 1.130695E+00 | -4.817746E-01 | 1.139147E-01 | -1.150899E-02 |
| 4 | 25.72861 | -2.152945E-02 | 3.894842E-01 | -2.245819E+00 | 5.961555E+00 | -8.961E+00 | 8.171327E+00 | -4.496654E+00 | 1.376601E+00 | -1.80369E-01 |
| 5 | -6.595814 | -2.516725E-01 | 4.561841E+00 | -3.114181E+01 | 1.24766E+02 | -3.101231E+02 | 4.872015E+02 | -4.706478E+02 | 2.551771E+02 | -5.941673E+01 |
| 6 | -89.37349 | 1.643011E-01 | -2.528672E-01 | -7.871114E-02 | 4.079191E+00 | -1.433994E+01 | 2.502954E+01 | -2.456281E+01 | 1.294582E+01 | -2.860219E+00 |
| 7 | 14.32742 | 2.123609E-01 | -6.408694E-01 | 2.611068E+00 | -6.255016E+00 | 8.779641E+00 | -6.77002E+00 | 1.901818E+00 | 7.151153E-01 | -4.349869E-01 |
| 8 | -39.54546 | -3.437992E-02 | 1.71068E-02 | -4.741159E-02 | 7.718685E-02 | -6.003864E-02 | 2.491713E-02 | -5.570074E-03 | 6.185231E-04 | -2.565838E-05 |
| 9 | -0.02496859 | -1.728277E-01 | 3.413265E-01 | -3.678102E-01 | 2.203565E-01 | -6.685405E-02 | 5.15555E-03 | 2.507877E-03 | -6.859555E-04 | 5.188861E-05 |
| 10 | -4.209917 | -3.533435E-01 | 7.657765E-01 | -8.637425E-01 | 5.749303E-01 | -2.37979E-01 | 6.265711E-02 | -1.035144E-02 | 9.959457E-04 | -4.334503E-05 |
| 11 | -3.44108 | -1.224566E-01 | 2.65222E-01 | -2.80902E-01 | 1.785743E-01 | -7.488244E-02 | 2.109851E-02 | -3.836735E-03 | 4.033499E-04 | -1.844833E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.48 | mm | 0.0299 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.8 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
