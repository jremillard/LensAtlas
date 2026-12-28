# Miniature camera lens, 6 elements, 4.841 mm, f/2.05

- lens: US9766430B2/example-4
- source: US9766430B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.841
- f_number: 2.05
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.841 mm at f/2.05, with a half field of 40.3 degrees.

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
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.127 | air | stop |
| 2 | 2.47253 | 0.816 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 9.22678 | 0.123 | air | asphere |
| 4 | 11.52862 | 0.308 | 1.6335 / 23.62 | element 2, asphere |
| 5 | 3.481 | 0.259 | air | asphere |
| 6 | 5.96027 | 0.737 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -7.88041 | 1.084 | air | asphere |
| 8 | -4.17527 | 0.5 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.39378 | 0.055 | air | asphere |
| 10 | 255.57504 | 0.349 | 1.6335 / 23.62 | element 5, asphere |
| 11 | 6.7427 | 0.505 | air | asphere |
| 12 | -19.32071 | 0.267 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 1.93353 | 0.582 | air | asphere |
| 14 | infinity | 0.214 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.351 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.749293 | -1.4368779E-03 | -1.613641E-02 | 7.8182475E-02 | -3.8258422E-01 | 9.1673572E-01 | -9.2120854E-01 | -2.7572437E-01 |
| 3 | -5.4523794 | 3.0128326E-03 | -8.0120371E-02 | 3.4700596E-01 | -1.9060526E+00 | 5.3184298E+00 | -8.0032675E+00 | 6.0576513E+00 |
| 4 | -336.32739 | 9.4088056E-06 | -8.7019646E-02 | 5.2671745E-04 | 3.3716938E-02 | -5.8349001E-02 | 1.6682655E-01 | -8.7054404E-02 |
| 5 | -20.202039 | -2.8510556E-06 | -3.26199E-02 | 2.3146515E-02 | -8.7729446E-02 | 2.3673052E-01 | -2.0369712E-01 | 1.7851898E-02 |
| 6 | 13.884788 | 1.5464019E-04 | -8.7091146E-02 | 1.4978687E-01 | -1.5264388E-01 | -1.1551894E-01 | 2.4149277E-01 | 7.3041834E-02 |
| 7 | 17.174546 | -3.236299E-02 | 4.6495132E-01 | -3.7543317E+00 | 1.5762124E+01 | -3.8596297E+01 | 5.6358573E+01 | -4.4341025E+01 |
| 8 | -165.30053 | 9.6008348E-04 | -4.4924005E-01 | 6.8644792E-01 | -2.3597212E-01 | -1.9016285E-01 | -1.7795813E-02 | 2.5507133E-01 |
| 9 | -1.16789934 | 2.0670531E-03 | 9.9251335E-02 | 2.8509513E-01 | -7.3911529E-01 | 6.8648734E-01 | -3.1450448E-01 | 5.7655969E-02 |
| 10 | -4.2013726 | 8.3100388E-04 | 2.4854503E-01 | -1.7158774E-01 | -1.0694036E-01 | 1.0661753E-01 | -1.3876035E-02 | 1.9252084E-03 |
| 11 | -6.6426851 | -1.7761484E-03 | 1.2438763E-01 | -7.9965865E-02 | -3.0422433E-02 | -1.2648506E-02 | 2.0649228E-02 | 2.4033616E-02 |
| 12 | -26.64741 | -3.4689445E-04 | 7.3413425E-02 | -1.3728923E-01 | 3.2133394E-02 | 3.0328824E-02 | -2.1091103E-02 | 1.4052175E-02 |
| 13 | -4.4503748 | -1.0005698E-03 | -3.4316258E-02 | -5.31033E-02 | 6.2483761E-02 | -2.3012476E-02 | 8.2280176E-03 | -5.1427016E-03 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 1.3796476E+00 | -7.3345087E-01 | -6.6503753E-01 | 9.7059382E-01 | -4.1942928E-01 | 4.9393647E-02 | 6.7032301E-03 |
| 3 | -1.1465254E+00 | -6.2702133E-01 | -1.6217802E+00 | 3.1589566E+00 | -2.1310865E+00 | 6.68336E-01 | -8.1847388E-02 |
| 4 | -7.2146824E-02 | -4.5932494E-02 | 1.9304082E-01 | -1.0184721E-01 | -1.4523084E-02 | 2.5238492E-02 | -5.8519956E-03 |
| 5 | 4.026044E-02 | -4.6279577E-02 | 1.2812224E-01 | -8.773101E-02 | -5.1698582E-02 | 7.2671512E-02 | -1.9735558E-02 |
| 6 | -3.855511E-01 | 3.1864336E-01 | -1.9480034E-01 | 1.7834023E-01 | -1.030235E-01 | 8.5639138E-03 | 8.4231199E-03 |
| 7 | 5.0230057E+00 | 2.7360987E+01 | -3.0617579E+01 | 1.6642951E+01 | -5.0267985E+00 | 7.7142527E-01 | -4.1053643E-02 |
| 8 | -1.1139532E-01 | -4.8310704E-02 | 3.353928E-02 | 6.2107782E-03 | -6.609548E-03 | 7.7182771E-04 | 8.9286019E-05 |
| 9 | 2.1229315E-02 | -3.1098737E-02 | 2.1116101E-02 | -6.2410344E-03 | -5.8922931E-04 | 7.3435287E-04 | -1.1294691E-04 |
| 10 | -5.1542333E-03 | 1.017612E-04 | 8.2558612E-04 | -1.2110395E-04 | 1.0964147E-05 | -1.2840366E-05 | 2.1228128E-06 |
| 11 | -2.6844532E-02 | 7.3157986E-03 | 9.114118E-04 | -1.1005297E-03 | 3.7054499E-04 | -7.2191019E-05 | 6.3345231E-06 |
| 12 | -1.028987E-02 | 3.8143418E-03 | -1.786592E-04 | -3.4147837E-04 | 1.2170013E-04 | -1.7737861E-05 | 9.9456704E-07 |
| 13 | 1.4949349E-03 | 1.2805758E-04 | -1.3848137E-04 | 1.6366563E-05 | 1.5652627E-06 | -2.7084684E-07 | -4.104583E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.841 | mm | 0.0194 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.074 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
