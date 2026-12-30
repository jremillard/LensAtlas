# Camera lens, 6 elements, 1.35 mm, f/2.0

- lens: US8902516B2/example-3
- source: US8902516B2
- example: Example 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.35
- f_number: 2.0
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 1.35 mm at f/2.0.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table. The text says that the full field of all examples is about 187
  to 213 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.3524 | 1.1 | 1.7725 / 49.6 | element 1 |
| 2 | 4.4984 | 2.35679 | air |  |
| 3 | -11.3495 | 1.04 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 2.1197 | 1.0821 | air | asphere |
| 5 | 3.4613 | 2.7 | 1.6336 / 23.6 | element 3, asphere |
| 6 | 9.5676 | 0.4006 | air | asphere |
| 7 | infinity | 0.3 | air | stop |
| 8 | 6.9466 | 2.65027 | 1.755 / 52.3 | element 4 |
| 9 | -3.2558 | 0.2 | air |  |
| 10 | -4.6898 | 0.8 | 1.9229 / 18.9 | element 5 |
| 11 | infinity | 0.15 | air |  |
| 12 | 6.2734 | 2.70945 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -2.2213 | 2 | air | asphere |
| 14 | infinity | 0.70066 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.20776 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.0 | 3.7551531E-02 | -1.2892048E-03 | -1.3302647E-03 | -2.9256774E-04 | -2.902221E-05 | 4.2228128E-06 | 3.1139496E-08 |
| 4 | -1.0 | 8.0359552E-02 | -3.212146E-02 | 2.2191449E-02 | 9.5559299E-03 | 2.7167009E-04 | -1.1884789E-03 | -7.0610793E-04 |
| 5 | -1.0 | -7.3639082E-04 | 2.1768367E-02 | 2.0504466E-03 | 1.496187E-03 | 4.8446076E-04 | -2.9568921E-04 | -2.4016807E-04 |
| 6 | -1.0 | -1.2031605E-03 | 2.0753176E-02 | 1.1235278E-02 | -2.1121387E-02 | 1.172283E-02 | 2.1126024E-02 | 2.3204559E-04 |
| 12 | -1.0 | 2.5501041E-03 | -8.1338797E-03 | 3.6277463E-04 | 4.1568374E-04 | 7.2781037E-05 | -3.2532707E-06 | -5.0506636E-06 |
| 13 | -1.0 | -6.7882388E-04 | 1.4529059E-02 | -1.9449092E-03 | -8.2324579E-04 | 7.7504874E-06 | 8.9265676E-05 | 3.1465481E-05 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 1.0294459E-06 | 2.3052006E-07 | 2.7683302E-08 | -5.2173746E-09 | -4.7459452E-09 | -1.6959921E-09 | -3.6295172E-10 |
| 4 | -2.8067345E-04 | -7.6680267E-05 | -8.44221E-08 | 7.6874514E-06 | 7.0298694E-06 | 3.5287852E-06 | 1.1899077E-06 |
| 5 | -3.3391941E-05 | 4.2491904E-05 | 2.7082304E-05 | 5.9213419E-06 | -2.7338979E-06 | -3.4002279E-06 | -1.7665238E-06 |
| 6 | -1.8841767E-02 | -1.753039E-02 | 1.2960253E-02 | -1.8593865E-02 | 8.3206254E-02 | -7.338124E-02 | -3.3162449E-02 |
| 12 | -1.3565631E-06 | -1.401539E-07 | 2.7436323E-08 | -3.066247E-08 | -2.6139702E-08 | -8.3148057E-09 | 2.4139814E-09 |
| 13 | 4.6781939E-06 | -2.2174023E-06 | -1.6568921E-06 | -5.5400788E-07 | -4.2760435E-08 | 6.2048172E-08 | 6.7894662E-08 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -1.4528507E-11 | 4.0903279E-11 | 8.7476565E-12 | -1.3621097E-12 |
| 4 | 1.2808857E-07 | -1.4480953E-07 | -1.0667854E-07 | 1.0583634E-08 |
| 5 | -3.019624E-07 | 2.4621297E-07 | 2.4299686E-07 | -5.9144405E-08 |
| 6 | 1.2103157E-01 | -1.0995504E-01 | 4.078907E-02 | -3.7440283E-03 |
| 12 | 5.6444952E-09 | 2.6279788E-09 | -1.0468448E-09 | -2.8130423E-10 |
| 13 | -2.1302783E-08 | 1.0544992E-08 | -5.8603043E-09 | 8.1807959E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.35 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -7.84 | mm | 0.0627 | printed | lens table of Example 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -3.26 | mm | 0.0261 | printed | lens table of Example 3 in text.md |
| f_element5 | focal length of element 5 in air |  | -5.08 | mm | 0.0406 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.7 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A15 of surface 5 is -3.4002279E-06, the patent text has -3.4002279E-05. The
  sister examples have this power of ten, and the picture away from the axis is sharper with it.
- The F-number 2.0 is the one the text gives for all examples.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
