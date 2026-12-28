# Wide-angle lens, 6 elements, 3.12 mm, f/2.28

- lens: US9841582B2/example-3
- source: US9841582B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.12
- f_number: 2.28
- half_field_deg: 60.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 7 aspheric surfaces. The focal length is 3.12 mm at f/2.28, with a half field of
60.4 degrees.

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
- Half field: 60.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.3769 | 1.23 | 1.755 / 52.32 | element 1 |
| 2 | 3.6839 | 1.5 | air |  |
| 3 | -6.1953 | 0.7814 | 1.53409 / 55.87 | element 2, asphere |
| 4 | 8.977 | 0.7905 | air | asphere |
| 5 | 9.5002 | 4.6222 | 1.717 / 47.93 | element 3 |
| 6 | -5.2838 | -0.06 | air |  |
| 7 | infinity | 1.1525 | air | stop |
| 8 | 4.2077 | 1.0286 | 1.6336 / 23.61 | element 4, asphere |
| 9 | 1.8157 | 3.2657 | 1.53409 / 55.87 | element 5, asphere |
| 10 | -5.4101 | 0.298 | air | asphere |
| 11 | -7.8482 | 0.7346 | 1.6336 / 23.61 | element 6, asphere |
| 12 | 66.1887 | 3.055 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -10.743882 | -8.0671836E-16 | 5.1933969E-02 | -1.1111083E-01 | 1.1955087E-01 | -6.7027402E-02 | 1.7091635E-02 | 7.7776487E-04 |
| 4 | 2.084736 | -1.5079618E-14 | 7.4930289E-02 | -1.6824931E-01 | 2.3403624E-01 | -1.9721228E-01 | 1.1086153E-01 | -3.803101E-02 |
| 8 | -2.3565018 | -1.3934049E-17 | 1.7162523E-03 | -4.00138E-03 | 1.4823034E-02 | -1.8330556E-02 | 1.0004785E-02 | -4.8643886E-04 |
| 9 | -2.00482 | -7.4643415E-16 | 3.3607737E-02 | -7.1777723E-02 | 5.3595992E-02 | 4.42652E-02 | -8.8258715E-02 | 4.2372209E-02 |
| 10 | -1.55065889 | -9.3669237E-16 | -1.1345694E-01 | 2.5584561E-01 | -4.0496531E-01 | 4.2675007E-01 | -2.3635339E-01 | 2.3143774E-02 |
| 11 | -10.375942 | -9.7333568E-18 | -1.1130787E-01 | 5.9809326E-03 | 5.8829681E-02 | 4.3873658E-03 | -3.0455344E-02 | -2.0853571E-03 |
| 12 | -10.939845 | 4.7096188E-18 | -3.7115715E-02 | -3.9145633E-02 | 3.8035044E-02 | 2.9009433E-02 | -2.8827989E-02 | -8.8366788E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.6648099E-03 | 3.6271656E-04 | 6.7419631E-06 | -1.518902E-05 | 2.1444869E-06 | 8.4657216E-08 | -5.3054632E-08 |
| 4 | 1.7633615E-03 | 5.1398368E-03 | -2.0146362E-03 | 6.2403131E-05 | 1.2099727E-04 | -2.2960751E-05 | -3.4349351E-07 |
| 8 | -1.9666259E-03 | 7.1785632E-04 | 6.0457342E-05 | -8.7874901E-05 | 1.3048504E-05 | 3.5652093E-06 | -1.2224705E-06 |
| 9 | 4.4953506E-03 | -1.1264224E-02 | 3.7681175E-03 | 1.9870063E-04 | -5.8259224E-04 | 1.4917868E-04 | 2.1644559E-05 |
| 10 | 4.4153658E-02 | -2.0320875E-02 | 3.2343818E-04 | 1.8242349E-03 | -4.1927662E-04 | -7.7206122E-06 | 2.0278792E-05 |
| 11 | 1.1855433E-02 | 3.9943428E-04 | -2.9786227E-03 | -1.772015E-05 | 4.7175534E-04 | -5.512756E-06 | -4.5870022E-05 |
| 12 | 1.2079264E-02 | 1.346107E-03 | -2.999207E-03 | -8.339853E-05 | 4.6643294E-04 | -2.7423962E-06 | -4.5000753E-05 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 4.2160982E-09 | 2.4593307E-10 | -5.2794542E-11 | 2.1475929E-12 |
| 4 | 4.0964844E-07 | -5.8958731E-08 | 1.161394E-08 | -1.0886703E-09 |
| 8 | 2.7603442E-09 | 3.394029E-08 | -2.228182E-09 | -1.8033436E-10 |
| 9 | -1.4183386E-05 | 7.6025496E-07 | 3.8902497E-07 | -4.7774775E-08 |
| 10 | -4.42772E-06 | 1.0775476E-07 | 1.2271354E-07 | -1.4898332E-08 |
| 11 | 8.3380668E-07 | 2.5013295E-06 | -3.4580389E-08 | -5.8425101E-08 |
| 12 | 6.2951627E-07 | 2.4614776E-06 | -2.346881E-08 | -5.8060306E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.12 | mm | 0.0125 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
