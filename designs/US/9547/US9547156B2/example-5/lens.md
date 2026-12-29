# Miniature camera lens, 5 elements, 3.75 mm

- lens: US9547156B2/example-5
- source: US9547156B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 2.4
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.75 mm.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop |
| 2 | 1.374 | 0.66 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 11.1429 | 0.05 | air | asphere |
| 4 | -48.8711 | 0.28 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 5.133 | 0.47 | air | asphere |
| 6 | -41.2874 | 0.28 | 1.61399 / 25.48 | element 3, asphere |
| 7 | 14.0917 | 0.26 | air | asphere |
| 8 | -3.0436 | 0.71 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -0.9006 | 0.32 | air | asphere |
| 10 | -4.3921 | 0.41 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.3381 | 0.56 | air | asphere |
| 12 | infinity | 0.31 | 1.567 / 37.8 |  |
| 13 | infinity | 0.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1901862 | -5.9678489E-02 | 6.9133354E-01 | -4.8831426E+00 | 3.3776154E+01 | -1.9351408E+02 | 8.2141405E+02 | -2.5139337E+03 |
| 3 | -1716.641 | -1.2171319E-01 | 6.4256479E-01 | -1.1570549E+00 | -1.2188704E+00 | 7.898004E+00 | -9.0620367E+00 | -4.1100977E+00 |
| 4 | -523.63512 | -5.9848594E-02 | 6.148873E-02 | -2.1457141E-01 | 8.6704191E+00 | -7.7261282E+01 | 3.6872026E+02 | -1.1488651E+03 |
| 5 | -2.2821528 | 4.8879045E-02 | -4.22907E-01 | 2.0554809E+00 | -4.1695212E+00 | 1.7945433E+00 | 8.295286E+00 | -1.3690113E+01 |
| 6 | -16613091 | -8.9277437E-02 | 5.6698005E-01 | -3.4900108E+00 | 6.7006545E+00 | -2.7286803E+00 | -1.1900861E+01 | 1.9213039E+01 |
| 7 | -5.166905 | 6.533565E-03 | -5.0718806E-01 | 3.5567295E+00 | -2.3083415E+01 | 1.0250077E+02 | -3.2830051E+02 | 7.7187532E+02 |
| 8 | -0.80981919 | -3.9015593E-02 | 1.0487653E-01 | 5.6550228E-01 | -6.2423555E+00 | 2.7330751E+01 | -7.7705106E+01 | 1.592606E+02 |
| 9 | -1.24967806 | -5.0509165E-03 | 2.9312743E-01 | -7.3449983E-01 | 3.9294337E+00 | -1.5807636E+01 | 4.0205017E+01 | -7.1158873E+01 |
| 10 | -3.1158494 | -9.6657959E-02 | 3.9471047E-01 | -1.1425681E+00 | 2.9806394E+00 | -6.7857101E+00 | 1.1977614E+01 | -1.5694273E+01 |
| 11 | -0.985889546 | 6.9987772E-03 | -8.5580393E-01 | 1.5066008E+00 | -1.9518585E+00 | 2.8084536E+00 | -4.1552249E+00 | 4.9292548E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 5.6019741E+03 | -9.1746966E+03 | 1.0988791E+04 | -9.3794369E+03 | 5.3948158E+03 | -1.8677851E+03 | 2.9288377E+02 |
| 3 | 1.1182654E+01 | -1.5886249E+00 | 1.0406913E+01 | -4.0447728E+01 | 4.392684E+01 | -1.9159457E+01 | 2.8671824E+00 |
| 4 | 2.536722E+03 | -4.1060753E+03 | 4.873471E+03 | -4.1258351E+03 | 2.3500969E+03 | -8.0310734E+02 | 1.2381925E+02 |
| 5 | 4.4081346E+00 | -1.2223611E-02 | 1.1352311E+01 | -1.2278622E+01 | -3.5252223E+00 | 1.02116E+01 | -3.8031136E+00 |
| 6 | -4.6723471E+00 | -7.5326302E+00 | -6.9584014E+00 | 2.2529237E+01 | -1.5458205E+01 | 3.5339822E+00 | -1.8488886E-01 |
| 7 | -1.3383494E+03 | 1.7046296E+03 | -1.572136E+03 | 1.0193849E+03 | -4.3976797E+02 | 1.131482E+02 | -1.3125377E+01 |
| 8 | -2.4088747E+02 | 2.6873078E+02 | -2.1866803E+02 | 1.2681451E+02 | -4.9961576E+01 | 1.2029267E+01 | -1.3349668E+00 |
| 9 | 9.2218755E+01 | -8.837962E+01 | 6.1747339E+01 | -3.0420908E+01 | 9.9672546E+00 | -1.9427208E+00 | 1.6986318E-01 |
| 10 | 1.4992139E+01 | -1.0320159E+01 | 5.0435113E+00 | -1.7026091E+00 | 3.7684243E-01 | -4.9148064E-02 | 2.8602585E-03 |
| 11 | -4.2717262E+00 | 2.6559634E+00 | -1.1739859E+00 | 3.6091325E-01 | -7.3488422E-02 | 8.9169626E-03 | -4.8760811E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.94 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
