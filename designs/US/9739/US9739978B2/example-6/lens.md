# Miniature camera lens, 6 elements, 4.48 mm, f/2.19

- lens: US9739978B2/example-6
- source: US9739978B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.48
- f_number: 2.19
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.48 mm at f/2.19, with a half field of 37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14946 | air | stop |
| 2 | 2.02245 | 0.7501 | 1.54488 / 54.867 | element 1, asphere |
| 3 | -52.10802 | 0.0642 | air | asphere |
| 4 | 5.89422 | 0.23559 | 1.6335 / 24.6 | element 2, asphere |
| 5 | 2.36956 | 0.54524 | air | asphere |
| 6 | 14.09037 | 0.38424 | 1.54488 / 54.867 | element 3, asphere |
| 7 | 12.08155 | 0.52746 | air | asphere |
| 8 | -41.66599 | 0.55299 | 1.54488 / 54.867 | element 4, asphere |
| 9 | -1.65911 | 0.08626 | air | asphere |
| 10 | -4.11417 | 0.30396 | 1.6335 / 24.6 | element 5, asphere |
| 11 | -3.778 | 0.30655 | air | asphere |
| 12 | -100.00057 | 0.5016 | 1.54488 / 54.867 | element 6, asphere |
| 13 | 1.4663 | 0.47831 | air | asphere |
| 14 | infinity | 0.25111 | 1.51633 / 64.141 |  |
| 15 | infinity | 0.51276 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0911264 | -6.642454E-02 | 3.7252251E-01 | -7.0487176E-01 | -1.1777617E+00 | 8.0280017E+00 | -1.6560746E+01 | 1.7921874E+01 |
| 3 | -682.30459 | -2.7405631E-01 | 1.2161412E+00 | -6.6565026E+00 | 2.5856839E+01 | -6.1304302E+01 | 9.2089456E+01 | -8.941634E+01 |
| 4 | -50.186932 | -3.5324233E-01 | 1.6922199E+00 | -1.0197537E+01 | 3.9424741E+01 | -8.8268816E+01 | 1.2140583E+02 | -1.0483861E+02 |
| 5 | -8.2909569 | -6.2486184E-02 | -5.7163635E-01 | 5.1296137E+00 | -2.0901677E+01 | 5.456025E+01 | -9.2348839E+01 | 9.9978999E+01 |
| 6 | 75.305076 | -3.625706E-01 | 3.0322742E+00 | -2.0928836E+01 | 8.2758339E+01 | -2.042384E+02 | 3.265743E+02 | -3.3933753E+02 |
| 7 | -41.894661 | -1.7685186E-01 | 9.1178715E-01 | -6.5463808E+00 | 2.4950103E+01 | -5.7695772E+01 | 8.5398283E+01 | -8.1715261E+01 |
| 8 | -13.69041 | -1.539867E-01 | 1.1417864E+00 | -3.9784964E+00 | 7.8559543E+00 | -9.5760649E+00 | 7.4174364E+00 | -3.6176509E+00 |
| 9 | -0.611378 | -6.9345814E-02 | 1.1450636E-01 | 6.2087492E-01 | -1.9880747E+00 | 2.7850516E+00 | -2.2723448E+00 | 1.2003565E+00 |
| 10 | -3.8032853 | -9.0546699E-02 | 3.5746768E-01 | -5.6837764E-01 | 5.5977945E-01 | -5.154558E-01 | 4.5267784E-01 | -2.7761149E-01 |
| 11 | -1.033828042 | 9.599579E-02 | -1.1630574E-01 | 2.3899325E-01 | -4.7842693E-01 | 4.4397137E-01 | -1.8371428E-01 | 1.9660316E-02 |
| 12 | 5.7017818 | -1.2203361E-01 | -8.0343777E-02 | 3.2625256E-01 | -3.8679489E-01 | 2.6640072E-01 | -1.1112213E-01 | 2.8253378E-02 |
| 13 | -6.1367325 | -1.4940508E-01 | 1.7846543E-01 | -1.8195125E-01 | 1.6864689E-01 | -1.0688787E-01 | 4.0365043E-02 | -7.961566E-03 |

| surface | A11 | A12 | A13 |
|---|---|---|---|
| 2 | -1.0665016E+01 | 3.1602968E+00 | -3.2797393E-01 |
| 3 | 5.4670145E+01 | -1.9189536E+01 | 2.9557563E+00 |
| 4 | 5.5212365E+01 | -1.6052686E+01 | 1.9467874E+00 |
| 5 | -6.676998E+01 | 2.5057606E+01 | -4.0386306E+00 |
| 6 | 2.2164448E+02 | -8.2837655E+01 | 1.3537819E+01 |
| 7 | 4.9029256E+01 | -1.6806144E+01 | 2.5157615E+00 |
| 8 | 1.0535738E+00 | -1.6104073E-01 | 9.0201165E-03 |
| 9 | -4.3122827E-01 | 9.899887E-02 | -1.0748008E-02 |
| 10 | 1.0072908E-01 | -1.9412368E-02 | 1.5356484E-03 |
| 11 | 9.5273869E-03 | -3.261762E-03 | 3.0193945E-04 |
| 12 | -4.5216179E-03 | 4.8435118E-04 | -3.0250784E-05 |
| 13 | 3.9093011E-04 | 1.2156146E-04 | -1.6097231E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.48 | mm | 0.0179 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.16 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
