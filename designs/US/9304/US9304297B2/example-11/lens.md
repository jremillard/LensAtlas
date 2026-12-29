# Miniature camera lens, 6 elements, 2.89 mm

- lens: US9304297B2/example-11
- source: US9304297B2
- example: Example 11, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.89
- f_number: 2.85
- half_field_deg: 51.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.89 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.31571 | 0.527 | 1.53385 / 53.84 | element 1, asphere |
| 2 | -3.79925 | 0.09 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 2.48145 | 0.926 | 1.53385 / 53.84 | element 2, asphere |
| 5 | -0.98326 | 0.07 | air | asphere |
| 6 | -1.40368 | 0.3 | 1.63351 / 23.63 | element 3, asphere |
| 7 | -8.75319 | 0.859 | air | asphere |
| 8 | -0.84607 | 0.577 | 1.53385 / 53.84 | element 4, asphere |
| 9 | -0.86195 | 0.07 | air | asphere |
| 10 | 43.07915 | 0.34 | 1.63351 / 23.63 | element 5, asphere |
| 11 | 11.00956 | 0.15 | air | asphere |
| 12 | 2.04705 | 0.474 | 1.53385 / 53.84 | element 6, asphere |
| 13 | 1.92523 | 0.4 | air | asphere |
| 14 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.515 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.61726627 | 4.6584497E-03 | 3.7767486E-04 | -2.7342331E-03 | -4.9418422E-03 | -5.7620255E-03 | 2.0265394E-03 | 2.842096E-02 |
| 2 | -1.58883556 | -1.7563496E-04 | -1.2637067E-05 | -2.5714514E-05 | -1.7980538E-02 | -9.505661E-02 | 2.9583359E-02 | 2.4526859E-01 |
| 4 | -23.869515 | 2.0391271E-03 | 2.6285521E-01 | -5.1054859E-01 | 4.3407034E-01 | -1.2400145E-01 | -4.7307691E-01 | 6.3121385E-01 |
| 5 | -0.21924989 | 2.3658275E-01 | -3.1523254E-02 | 1.2330183E-01 | -2.2857097E-01 | -1.066491E-01 | 5.2958531E-02 | -1.1720575E-01 |
| 6 | -4.0363826 | 2.0762168E-01 | -2.1605583E-01 | 8.6865879E-02 | -3.2496708E-01 | -1.4333517E-01 | 2.5883482E-01 | -2.5684075E-02 |
| 7 | -7.0051831 | 3.4723023E-02 | -8.5152412E-02 | 4.3005558E-01 | -9.948884E-01 | 8.6635508E-01 | -2.4456346E-01 | -2.6212124E-02 |
| 8 | -0.79302926 | -2.58253E-01 | 1.1424705E+00 | -3.1255552E+00 | 5.097227E+00 | -4.2057663E+00 | 1.2419463E+00 | 4.5790454E-01 |
| 9 | -0.969194117 | -2.3870152E-01 | 7.8526394E-01 | -1.7730761E+00 | 1.9865915E+00 | -9.7865302E-01 | -6.9916549E-02 | 2.7027304E-01 |
| 10 | -0.54868962 | -4.0970756E-05 | -4.7693191E-02 | -8.2209806E-03 | -7.9065709E-04 | 6.2794215E-04 | 5.549791E-04 | 2.7464894E-05 |
| 11 | -2.000009 | -8.9185908E-02 | 2.6118674E-02 | -2.7140366E-03 | -2.4187394E-03 | -1.0817768E-03 | -3.8923527E-04 | 1.5380973E-05 |
| 12 | -4.3209658 | 8.1468624E-02 | -5.3645148E-01 | 4.7514598E-01 | -1.3909847E-01 | -4.0990568E-02 | 4.2392858E-02 | -1.133816E-02 |
| 13 | -8.1857281 | 8.6517754E-02 | -2.3689236E-01 | 1.2076764E-01 | 3.0210676E-02 | -6.027684E-02 | 2.7522078E-02 | -5.6210969E-03 |

| surface | A10 |
|---|---|
| 1 | -1.0324513E-02 |
| 2 | -1.7899506E-02 |
| 4 | -3.5107072E-01 |
| 5 | 2.7395102E-01 |
| 6 | 1.0992968E-01 |
| 7 | 5.9939986E-03 |
| 8 | -2.8880724E-01 |
| 9 | -6.3458542E-02 |
| 10 | -7.9753015E-04 |
| 11 | 2.2023605E-04 |
| 12 | 1.0205333E-03 |
| 13 | 4.2538038E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89 | mm | 0.0116 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.01 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
