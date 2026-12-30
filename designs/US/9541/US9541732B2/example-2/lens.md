# Miniature camera lens, 6 elements, 2.5 mm, f/1.95

- lens: US9541732B2/example-2
- source: US9541732B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- f_number: 1.95
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is 2.5
mm at f/1.95, with a half field of 42.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.03005 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1728 | 0.4027 | 1.544 / 55.9 | element 1, asphere |
| 2 | -92.4939 | 0.0601 | air | asphere |
| 3 | infinity | 0.0107 | air | stop |
| 4 | 46.5614 | 0.1715 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.3593 | 0.1447 | air | asphere |
| 6 | 6.848 | 0.4232 | 1.544 / 55.9 | element 3, asphere |
| 7 | -10.4584 | 0.0942 | air | asphere |
| 8 | 52.7064 | 0.17 | 1.65 / 21.4 | element 4, asphere |
| 9 | 83.697 | 0.1875 | air | asphere |
| 10 | 77.9529 | 0.4781 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.9407 | 0.2083 | air | asphere |
| 12 | -1.4821 | 0.2058 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.2447 | 0.25 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1511 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.67454196 | 2.7537468E-02 | 5.587626E-02 | -1.775218E-01 | 2.6356089E-01 | -3.40305E-01 | 0 | 0 |
| 2 | 9895.9314 | 5.7156313E-02 | -9.2176852E-02 | 1.7274708E-01 | -3.9798378E-01 | 2.7483387E-01 | 0 | 0 |
| 4 | 3530.034 | 1.1256785E-01 | 1.0175697E-01 | -1.8262655E-01 | 5.8771633E-02 | 4.1058708E-01 | 0 | 0 |
| 5 | -1.49448607 | 1.1146134E-01 | 2.7786354E-01 | 1.9058188E-01 | -1.9515314E+00 | 4.8736568E+00 | 0 | 0 |
| 6 | 106.19146 | -1.3215132E-01 | -2.1854063E-01 | 4.1082384E-01 | -6.9887362E-01 | -7.8187424E-01 | 0 | 0 |
| 7 | 177.56846 | -2.2599453E-01 | -2.1212903E-01 | 1.1272842E-01 | -6.6488263E-01 | -2.2643419E-01 | 0 | 0 |
| 8 | 3765.2905 | -4.3132127E-01 | -3.4079704E-01 | 2.7238194E-01 | 6.0902873E-02 | -1.3238089E+00 | 0 | 0 |
| 9 | -1809.1728 | -3.8490478E-01 | -1.5434747E-01 | 8.1345356E-02 | 1.3560885E-01 | -2.5558542E-01 | 0 | 0 |
| 10 | 225.03251 | -1.3130069E-01 | -2.5807345E-01 | 1.6147425E+00 | -5.4272442E+00 | 9.0797962E+00 | -7.6982142E+00 | 2.0240113E+00 |
| 11 | -5.6623408 | -1.6365793E-01 | 1.8278324E-02 | 5.9374433E-01 | -6.0736285E-01 | -1.6928988E-01 | 3.6307309E-01 | -1.0332873E-01 |
| 12 | -2.9894736 | -5.6719881E-01 | 7.4284723E-01 | -7.2618911E-01 | 2.5432263E-01 | 5.8013592E-02 | 7.6966443E-02 | -8.0726493E-02 |
| 13 | -13.553001 | -2.9341391E-01 | 3.6179656E-01 | -3.1675505E-01 | 1.6971564E-01 | -6.2294276E-02 | 1.4875286E-02 | -1.6529661E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.57 | mm | 0.006 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
