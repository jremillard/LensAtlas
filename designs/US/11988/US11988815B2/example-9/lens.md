# Miniature camera lens, 5 elements, 2.81 mm, f/2

- lens: US11988815B2/example-9
- source: US11988815B2
- example: Example 9, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.81
- f_number: 2
- half_field_deg: 48.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 5
elements and 12 aspheric surfaces. The focal length is 2.81 mm at f/2, with a half field of 48.9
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
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.067 | air |  |
| 2 | 2.091 | 0.4544 | 1.535 / 55.69 | element 1, asphere |
| 3 | 9.0108 | 0.294 | air | asphere |
| 4 | 52.61 | 0.4555 | 1.535 / 55.69 | element 2, asphere |
| 5 | -4.1623 | 0.3137 | air | asphere |
| 6 | -1.3317 | 0.2723 | 1.671 / 19.24 | element 3, asphere |
| 7 | -2.8499 | 0.05 | air | asphere |
| 8 | 80.832 | 0.5434 | 1.544 / 55.93 | element 4, asphere |
| 9 | -1.9285 | 0.0508 | air | asphere |
| 10 | infinity | 0.386 | 1.535 / 55.69 | asphere |
| 11 | infinity | 0.1853 | air | asphere |
| 12 | 0.8926 | 0.4072 | 1.614 / 25.59 | element 5, asphere |
| 13 | 0.6745 | 0.7633 | air | asphere |
| 14 | infinity | 0.15 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 2.927928E+00 | -8.707770E-02 | 5.213086E-01 | -7.572974E+00 | 4.842113E+01 | -1.761534E+02 | 3.679086E+02 | -4.163666E+02 | 2.064688E+02 | -1.350499E+01 |
| 3 | 0.000000E+00 | -1.056914E-01 | 1.487505E-01 | -3.161001E+00 | 2.165962E+01 | -8.745285E+01 | 2.091941E+02 | -2.936265E+02 | 2.239320E+02 | -7.177253E+01 |
| 4 | 0.000000E+00 | -2.241316E-01 | 1.272970E+00 | -8.856455E+00 | 3.169996E+01 | -6.794046E+01 | 8.510355E+01 | -5.950615E+01 | 2.175801E+01 | -3.891827E+00 |
| 5 | 0.000000E+00 | -7.704442E-02 | -1.364826E+00 | 1.070710E+01 | -4.589723E+01 | 1.157720E+02 | -1.801288E+02 | 1.693304E+02 | -8.757457E+01 | 1.899342E+01 |
| 6 | 0.000000E+00 | -3.514147E-01 | -9.680265E-01 | 1.119098E+01 | -4.335726E+01 | 9.572261E+01 | -1.319577E+02 | 1.134963E+02 | -5.564427E+01 | 1.178876E+01 |
| 7 | 0.000000E+00 | -9.789131E-02 | -6.700198E-01 | 3.107069E+00 | -7.678988E+00 | 1.131293E+01 | -1.009723E+01 | 5.424784E+00 | -1.628824E+00 | 2.115500E-01 |
| 8 | 0.000000E+00 | 3.735296E-01 | -5.507401E-01 | 5.912107E-01 | -6.405217E-01 | 5.380793E-01 | -2.958975E-01 | 9.879352E-02 | -1.815794E-02 | 1.410405E-03 |
| 9 | 0.000000E+00 | 4.182756E-01 | -1.122066E-01 | -1.794801E-01 | 1.296539E-01 | 5.595756E-03 | -3.763660E-02 | 1.679014E-02 | -3.172444E-03 | 2.297568E-04 |
| 10 | -1.086950E+00 | 6.368862E-01 | -9.744002E-01 | 9.245234E-01 | -6.366663E-01 | 3.045430E-01 | -9.523383E-02 | 1.821908E-02 | -1.917337E-03 | 8.468092E-05 |
| 11 | 0.000000E+00 | 4.321130E-01 | -4.982682E-01 | 3.215130E-01 | -1.472398E-01 | 5.044307E-02 | -1.252071E-02 | 2.056117E-03 | -1.947662E-04 | 7.946645E-06 |
| 12 | -1.826914E+00 | -1.363414E-01 | -5.326182E-03 | 5.010111E-02 | -3.520124E-02 | 1.225101E-02 | -2.405929E-03 | 2.710834E-04 | -1.640353E-05 | 4.145240E-07 |
| 13 | -2.107284E+00 | -1.612274E-01 | 8.470234E-02 | -3.057842E-02 | 7.401953E-03 | -1.268143E-03 | 1.585019E-04 | -1.365302E-05 | 6.990766E-07 | -1.558070E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.81 | mm | 0.0112 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A20 of the surfaces 2 to 7 was missing in the file.
