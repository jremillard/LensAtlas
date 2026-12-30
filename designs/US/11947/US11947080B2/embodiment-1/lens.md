# Miniature camera lens, 7 elements, 6.229 mm, f/1.48

- lens: US11947080B2/embodiment-1
- source: US11947080B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.229
- f_number: 1.48
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 7 elements and 14 aspheric surfaces. The focal length is 6.229 mm at f/1.48, with a
half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.873 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.95 | 1.031 | 1.5806 / 60.08 | element 1, asphere |
| 2 | 8.482 | 0.143 | air | asphere |
| 3 | 6.624 | 0.349 | 1.67 / 19.39 | element 2, asphere |
| 4 | 5.406 | 0.875 | air | asphere |
| 5 | 35.203 | 0.175 | 1.67 / 19.39 | element 3, asphere |
| 6 | 11.72 | 0.031 | air | asphere |
| 7 | 21.776 | 0.735 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -25.479 | 0.503 | air | asphere |
| 9 | 6.937 | 0.509 | 1.64 / 23.54 | element 5, asphere |
| 10 | 3.436 | 0.236 | air | asphere |
| 11 | 2 | 0.649 | 1.5444 / 55.82 | element 6, asphere |
| 12 | 6.05 | 1.143 | air | asphere |
| 13 | -8.838 | 0.659 | 1.5444 / 55.82 | element 7, asphere |
| 14 | 5.762 | 0.453 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.32069 | -5.3856E-03 | 7.4526E-03 | -8.3484E-03 | 5.6372E-03 | -2.4131E-03 | 6.493E-04 | -1.0636E-04 |
| 2 | -21.568 | -4.2538E-03 | -3.5198E-03 | 8.0859E-03 | -7.0084E-03 | 3.5737E-03 | -1.1284E-03 | 2.1529E-04 |
| 3 | 8.2328 | -1.9738E-02 | 5.9977E-03 | -2.8402E-03 | 1.8138E-03 | -7.2997E-04 | 1.4653E-04 | -9.5976E-06 |
| 4 | 6.4203 | -9.1341E-03 | -5.2361E-03 | 1.5257E-02 | -1.6918E-02 | 1.1409E-02 | -4.8325E-03 | 1.2426E-03 |
| 5 | -156.59 | -2.8237E-02 | 1.9952E-02 | -3.352E-02 | 3.2206E-02 | -2.0078E-02 | 8.0033E-03 | -1.9585E-03 |
| 6 | -167.4 | -1.9607E-02 | 1.7857E-02 | -2.587E-02 | 1.462E-02 | -3.3163E-03 | -2.1737E-04 | 2.7482E-04 |
| 7 | 95.353 | -2.9177E-02 | 4.2237E-02 | -5.4612E-02 | 4.0563E-02 | -1.8277E-02 | 5.1512E-03 | -8.9371E-04 |
| 8 | -95.888 | -2.1866E-02 | 1.4285E-02 | -1.6528E-02 | 1.1901E-02 | -5.312E-03 | 1.48E-03 | -2.5062E-04 |
| 9 | -65.314 | -4.6896E-03 | 7.8986E-03 | -7.864E-03 | 3.2654E-03 | -6.6213E-04 | 1.8237E-05 | 1.8143E-05 |
| 10 | -25.297 | -3.5796E-02 | 2.054E-02 | -9.1187E-03 | 2.6318E-03 | -5.1711E-04 | 6.8105E-05 | -5.7568E-06 |
| 11 | -7.1981 | -2.054E-02 | 1.3647E-02 | -8.7688E-03 | 3.1603E-03 | -7.4231E-04 | 1.1178E-04 | -1.0296E-05 |
| 12 | -78.815 | 1.5136E-02 | -7.3802E-03 | 1.0847E-03 | -8.9535E-05 | 1.1983E-06 | 3.5527E-07 | -7.4016E-09 |
| 13 | 1.7919 | -4.6579E-02 | 1.1205E-02 | -1.816E-03 | 2.1977E-04 | -1.8017E-05 | 9.5313E-07 | -3.1176E-08 |
| 14 | -21.033 | -1.7226E-02 | 2.079E-03 | -6.0206E-05 | -2.4332E-05 | 3.8778E-06 | -2.7379E-07 | 1.0413E-08 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 9.6314E-06 | -3.705E-07 |
| 2 | -2.2657E-05 | 1.006E-06 |
| 3 | -7.9718E-07 | 9.4906E-08 |
| 4 | -1.7637E-04 | 1.0539E-05 |
| 5 | 2.6868E-04 | -1.5859E-05 |
| 6 | -5.2995E-05 | 3.4336E-06 |
| 7 | 8.7948E-05 | -3.7804E-06 |
| 8 | 2.3464E-05 | -9.1902E-07 |
| 9 | -3.2561E-06 | 1.7851E-07 |
| 10 | 2.8064E-07 | -5.8948E-09 |
| 11 | 5.2386E-07 | -1.1152E-08 |
| 12 | -1.4167E-09 | 5.6098E-11 |
| 13 | 5.7509E-10 | -4.5875E-12 |
| 14 | -2.0589E-10 | 1.6563E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.229 | mm | 0.0249 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
