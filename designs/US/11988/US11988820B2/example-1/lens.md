# Miniature camera lens, 6 elements, 5.53 mm, f/1.9

- lens: US11988820B2/example-1
- source: US11988820B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.53
- f_number: 1.9
- half_field_deg: 42.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 5.53 mm at f/1.9, with a half field of 42.7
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
- F-number 1.9 (focal length divided by entrance pupil diameter).
- Half field: 42.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.54 | air | stop |
| 2 | 2.0282 | 0.7734 | 1.544 / 55.93 | element 1, asphere |
| 3 | 5.4468 | 0.0863 | air | asphere |
| 4 | 6.2765 | 0.29 | 1.671 / 19.24 | element 2, asphere |
| 5 | 4.1752 | 0.4318 | air | asphere |
| 6 | 15.5621 | 0.4167 | 1.535 / 55.69 | element 3, asphere |
| 7 | 25.0346 | 0.482 | air | asphere |
| 8 | 5.8322 | 0.4 | 1.639 / 23.52 | element 4, asphere |
| 9 | 5.2173 | 0.3961 | air | asphere |
| 10 | -20.5823 | 0.952 | 1.535 / 55.69 | element 5, asphere |
| 11 | -1.7211 | 0.3683 | air | asphere |
| 12 | -10.5423 | 0.5221 | 1.535 / 55.69 | element 6, asphere |
| 13 | 1.7098 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 15 | infinity | 0.6712 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.771393E-02 | 1.502619E-01 | -4.384612E-01 | 7.711761E-01 | -8.467353E-01 | 5.839715E-01 | -2.458119E-01 | 5.768004E-02 | -5.787118E-03 |
| 3 | 0 | -5.056457E-02 | -4.044067E-02 | 2.434118E-01 | -4.750834E-01 | 5.510819E-01 | -3.986964E-01 | 1.74328E-01 | -4.177795E-02 | 4.157832E-03 |
| 4 | 0 | -8.851514E-02 | 6.581313E-02 | 3.060641E-02 | -1.227748E-01 | 1.639568E-01 | -1.290245E-01 | 6.001583E-02 | -1.463737E-02 | 1.353068E-03 |
| 5 | 0 | -3.077377E-02 | 3.498363E-02 | -6.764146E-02 | 3.898884E-01 | -9.066317E-01 | 1.10443E+00 | -7.528307E-01 | 2.732169E-01 | -4.113839E-02 |
| 6 | 0 | -1.1628E-02 | -2.015362E-01 | 5.729473E-01 | -9.047213E-01 | 7.771034E-01 | -3.042757E-01 | -1.535008E-02 | 5.143853E-02 | -1.166809E-02 |
| 7 | 0 | -7.78228E-02 | 1.743497E-01 | -5.328618E-01 | 9.684411E-01 | -1.093582E+00 | 7.694781E-01 | -3.280782E-01 | 7.750353E-02 | -7.745891E-03 |
| 8 | 0 | -3.348945E-02 | -6.170453E-02 | 9.977197E-02 | -8.488299E-02 | 4.14086E-02 | -1.122189E-02 | 1.282026E-03 | 4.389803E-05 | -1.54518E-05 |
| 9 | 0 | -2.010188E-02 | -5.7859E-02 | 6.757016E-02 | -4.637565E-02 | 2.056486E-02 | -5.900684E-03 | 1.048704E-03 | -1.03835E-04 | 4.343394E-06 |
| 10 | 0 | 2.949289E-02 | -3.550467E-02 | 1.275912E-02 | -3.823184E-03 | 1.091314E-03 | -2.119399E-04 | 2.393337E-05 | -1.426969E-06 | 3.489397E-08 |
| 11 | -6.223146 | -1.66563E-02 | 1.53522E-02 | -1.379924E-02 | 5.907609E-03 | -1.313769E-03 | 1.652649E-04 | -1.187952E-05 | 4.541921E-07 | -7.138855E-09 |
| 12 | 4.931887 | -5.589169E-02 | 1.121211E-02 | -6.387267E-04 | 1.357945E-05 | -8.673908E-06 | 1.680153E-06 | -1.312775E-07 | 4.812865E-09 | -6.916367E-11 |
| 13 | -7.687491 | -4.723849E-02 | 1.475135E-02 | -3.368824E-03 | 5.309471E-04 | -5.816102E-05 | 4.320403E-06 | -2.055932E-07 | 5.618302E-09 | -6.671705E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.53 | mm | 0.0221 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.3 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Field: the patent also prints the image height 5.16 mm.
