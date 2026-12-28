# Miniature camera lens, 6 elements, 6.553 mm, f/1.6

- lens: US10139590B2/example-3
- source: US10139590B2
- example: Example 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.553
- f_number: 1.6
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging
apparatus". It has 6 elements and 8 aspheric surfaces. The focal length is 6.553 mm at f/1.6, with a
half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.12956 | 0.85 | 1.58913 / 61.13 | element 1 |
| 2 | 6.40035 | 1.926 | air |  |
| 3 | infinity | 3.5 | 1.53156 / 55.12 | element 2, asphere |
| 4 | -8.90648 | 1.692 | air | asphere |
| 5 | infinity | 1.198 | air | stop |
| 6 | 11.61137 | 3.608 | 1.755 / 52.32 | element 3 |
| 7 | -11.61137 | 0.218 | air |  |
| 8 | 8.67631 | 1.233 | 1.6336 / 23.61 | element 4, asphere |
| 9 | 3.21958 | 0.604 | air | asphere |
| 10 | 8.71262 | 3.553 | 1.53156 / 55.12 | element 5, asphere |
| 11 | -8.11928 | 1.004 | air | asphere |
| 12 | 10.24151 | 1.364 | 1.6336 / 23.61 | element 6, asphere |
| 13 | 5.85914 | 0.5 | air | asphere |
| 14 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.758 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -8.9415823E-05 | -1.1899567E-03 | 7.5867201E-04 | -1.2440016E-04 | -7.5017724E-05 | 3.3451978E-05 |
| 4 | -5.8397263 | 0 | -1.7595448E-03 | 5.6879141E-05 | 9.1014461E-05 | 3.393291E-05 | -5.9785901E-05 | 1.4400936E-05 |
| 8 | -4.1893572 | 3.6630158E-18 | -7.5961223E-03 | -2.740842E-03 | 2.1547244E-03 | -1.2252576E-04 | -2.4732791E-04 | 6.2161237E-05 |
| 9 | -0.69130156 | 0 | -1.4245494E-02 | -3.0731848E-03 | 2.990161E-03 | 1.7319604E-04 | -5.3567575E-04 | 5.5252227E-05 |
| 10 | -0.02598061 | 1.5235972E-18 | -1.6415276E-03 | -5.1986844E-05 | 2.5088287E-04 | -4.1604935E-05 | -3.4581812E-05 | 1.7246167E-05 |
| 11 | -5.8151219 | 0 | -5.3590675E-03 | -3.2110885E-04 | 1.214335E-03 | -2.6156231E-05 | -1.4871945E-04 | 1.7611405E-05 |
| 12 | -0.33042077 | 0 | -1.2830959E-02 | -1.6423578E-03 | 9.100059E-04 | 1.49649E-03 | -8.6666426E-04 | -8.7432387E-05 |
| 13 | -1.8180864 | 8.8004679E-18 | -9.4965283E-03 | -2.5705618E-03 | 1.9738101E-03 | 1.8556376E-04 | -2.2605189E-04 | -6.3315176E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 6.7400099E-07 | -2.3554763E-06 | 1.996853E-07 | 7.5506858E-08 | -1.0005595E-08 | -9.6733561E-10 | 1.5431821E-10 |
| 4 | 5.1804866E-06 | -2.4096661E-06 | -2.8857288E-08 | 1.2385918E-07 | -9.8748503E-09 | -2.1511649E-09 | 2.6500947E-10 |
| 8 | 1.1756743E-05 | -5.7168309E-06 | -5.3633077E-08 | 2.2355335E-07 | -1.3009688E-08 | -3.2362282E-09 | 2.8807541E-10 |
| 9 | 5.3562217E-05 | -1.0141166E-05 | -2.548129E-06 | 6.2204377E-07 | 4.1580193E-08 | -1.3487842E-08 | 2.6908878E-10 |
| 10 | 2.5793701E-06 | -1.6048242E-06 | -8.4611105E-08 | 5.6628161E-08 | 1.5623939E-09 | -7.1881127E-10 | -1.3754231E-11 |
| 11 | 8.6336807E-06 | -1.7308312E-06 | -1.7316458E-07 | 6.5898206E-08 | -2.1796051E-09 | -8.9344392E-10 | 8.7178055E-11 |
| 12 | 1.9856547E-04 | -4.208126E-05 | -1.3069998E-05 | 5.9947844E-06 | -1.292057E-07 | -2.2374688E-07 | 2.6766886E-08 |
| 13 | 1.4153924E-05 | 6.4049107E-07 | -6.145297E-07 | -1.8852403E-08 | 1.3156812E-08 | 2.2139883E-10 | -1.0689213E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.553 | mm | 0.0262 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.851 | mm | 0.0154 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
