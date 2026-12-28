# Miniature camera lens, 6 elements, 4.687 mm, f/2.05

- lens: US9766430B2/example-5
- source: US9766430B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.687
- f_number: 2.05
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.687 mm at f/2.05, with a half field of 41.4 degrees.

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
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.143 | air | stop |
| 2 | 2.44441 | 0.8 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 3543.52402 | 0.108 | air | asphere |
| 4 | 9.43068 | 0.366 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 3.32772 | 0.539 | air | asphere |
| 6 | 15.16788 | 0.57 | 1.54488 / 54.87 | element 3, asphere |
| 7 | 32.54852 | 0.562 | air | asphere |
| 8 | -5.27571 | 0.821 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.16199 | 0.467 | air | asphere |
| 10 | -1009.08174 | 0.293 | 1.6335 / 23.62 | element 5, asphere |
| 11 | 1.93522 | 0.359 | air | asphere |
| 12 | -33.34334 | 0.3 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 7.70023 | 0.654 | air | asphere |
| 14 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.146 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.749293 | 8.3124401E-05 | -3.0939476E-02 | 1.8305347E-01 | -7.8693618E-01 | 1.8795379E+00 | -2.6670865E+00 | 2.2013029E+00 |
| 3 | -5.4523794 | 2.4046736E-05 | -2.5205225E-02 | -3.2936802E-02 | -2.2233798E-02 | 3.0773198E-01 | -4.2171876E-01 | 9.936363E-02 |
| 4 | -336.32739 | 4.5558157E-05 | -2.2209869E-03 | -3.1275062E-02 | 7.0561383E-02 | -3.0868922E-02 | -2.3314212E-02 | 7.2828759E-02 |
| 5 | -20.202039 | -3.6421728E-05 | 4.3044798E-02 | -1.1823558E-03 | -3.4308618E-02 | 6.7360151E-02 | 8.3970211E-03 | -1.1488685E-01 |
| 6 | 13.884788 | -2.5411067E-05 | -6.8520152E-02 | 5.3733216E-02 | -1.699824E-02 | -1.7496222E-01 | 2.6513061E-01 | -9.7334034E-02 |
| 7 | 17.174546 | 1.2934007E-04 | -8.1150572E-02 | 2.508996E-01 | -4.0023686E-01 | 1.9877824E-01 | 8.1942467E-02 | -1.1706667E-01 |
| 8 | -165.30053 | -5.1766699E-04 | -1.5320772E-01 | 1.9926307E-01 | 1.2163235E-01 | -3.8083887E-01 | 2.4837881E-01 | -3.6606052E-02 |
| 9 | -1.16789934 | -4.4291447E-05 | 1.5379992E-01 | 6.0586228E-02 | -2.2077583E-01 | 7.4912013E-02 | 7.7436732E-02 | -5.7788608E-02 |
| 10 | -4.2013726 | 2.945111E-03 | 1.5031146E-01 | -7.6725395E-02 | -1.4116344E-01 | 1.1826201E-01 | -1.2733113E-02 | -2.4807359E-02 |
| 11 | -6.6426851 | -1.1581717E-03 | 1.0416683E-02 | -2.2682501E-02 | -2.0020921E-02 | -1.0446597E-02 | 2.2209709E-02 | -4.2840479E-03 |
| 12 | -26.64741 | -6.1837195E-03 | 1.0821364E-01 | -2.7677365E-01 | 3.8519772E-01 | -4.2215301E-01 | 3.2295457E-01 | -1.5565174E-01 |
| 13 | -4.4503748 | 3.6937096E-03 | 5.1961443E-03 | 3.4367438E-02 | -1.1454665E-01 | 1.3158521E-01 | -8.1365387E-02 | 2.9155215E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -9.1279475E-01 | 6.080065E-03 | 2.190574E-01 | -1.9664017E-01 | 1.3498331E-01 | -5.6110653E-02 | 9.434045E-03 |
| 3 | 1.0133098E-01 | 1.0262043E-01 | -2.3332429E-01 | 7.9207351E-02 | 5.7209647E-02 | -4.8199593E-02 | 1.0148038E-02 |
| 4 | -9.258665E-02 | 1.849736E-02 | 4.5331004E-02 | -1.9448317E-02 | -1.2138292E-02 | 8.0399624E-03 | -8.5917458E-04 |
| 5 | 1.1429983E-01 | -5.8454871E-02 | 2.6060268E-02 | 6.6358145E-03 | -2.9496211E-02 | 2.0314346E-02 | -4.6189146E-03 |
| 6 | -6.6176537E-02 | 4.3090751E-02 | 2.6028858E-02 | -3.5395435E-02 | 2.1364176E-02 | -1.1278518E-02 | 3.2847622E-03 |
| 7 | 6.5327711E-02 | -9.4913966E-02 | 8.2992663E-02 | -9.6519554E-03 | -2.2245911E-02 | 1.1177919E-02 | -1.5734645E-03 |
| 8 | -2.4061906E-02 | 1.0078937E-02 | -2.5595891E-04 | -2.5477628E-03 | 2.2952774E-03 | -8.4865699E-04 | 1.1525972E-04 |
| 9 | -8.0729532E-03 | 1.4087824E-02 | 5.6000982E-03 | -9.9083095E-03 | 4.4554184E-03 | -9.6385508E-04 | 9.7829454E-05 |
| 10 | 1.6955224E-02 | -2.2792829E-03 | -3.5142262E-03 | 2.4359676E-03 | -7.1120563E-04 | 1.0206641E-04 | -5.9201903E-06 |
| 11 | -1.880648E-03 | 3.4060591E-04 | 1.3099581E-04 | -1.9302097E-05 | 2.3098386E-06 | -2.7441435E-06 | 4.4993814E-07 |
| 12 | 4.2544715E-02 | -3.7192892E-03 | -1.4863239E-03 | 5.6856219E-04 | -8.1945798E-05 | 4.7970427E-06 | -3.5237919E-08 |
| 13 | -5.8925007E-03 | 7.7155704E-04 | -2.7465251E-04 | 1.4103037E-04 | -3.8378858E-05 | 5.1662522E-06 | -2.7808429E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.687 | mm | 0.0187 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.938 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
