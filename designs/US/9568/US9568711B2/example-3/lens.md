# Miniature camera lens, 5 elements, 3.95 mm

- lens: US9568711B2/example-3
- source: US9568711B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: 2.6
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.95 mm.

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
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop |
| 2 | 1.53 | 0.68 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -9.6251 | 0.04 | air | asphere |
| 4 | 63.8202 | 0.29 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.8161 | 0.46 | air | asphere |
| 6 | -27.8346 | 0.28 | 1.61399 / 25.48 | element 3, asphere |
| 7 | 16.2178 | 0.26 | air | asphere |
| 8 | -2.6841 | 0.75 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -0.858 | 0.28 | air | asphere |
| 10 | -5.8276 | 0.32 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.3572 | 0.55 | air | asphere |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.16624656 | -7.1315057E-02 | 7.2180653E-01 | -5.1689612E+00 | 3.5999388E+01 | -2.0909649E+02 | 8.9907373E+02 | -2.7872872E+03 |
| 3 | -29.327038 | -1.2616191E-01 | 6.6073379E-01 | -1.1882773E+00 | -1.259569E+00 | 8.5588182E+00 | -9.9340548E+00 | -4.5906707E+00 |
| 4 | -748726.74 | -4.7548465E-02 | 9.0108561E-02 | -2.2701518E-01 | 9.2341977E+00 | -8.3479651E+01 | 4.0360225E+02 | -1.2737282E+03 |
| 5 | -0.910696747 | 3.1636657E-02 | -4.8171518E-01 | 2.1530659E+00 | -4.4431058E+00 | 1.9372773E+00 | 9.0774649E+00 | -1.5171445E+01 |
| 6 | -3675281.1 | -7.566506E-02 | 6.3115682E-01 | -3.7313615E+00 | 7.1250252E+00 | -2.8889621E+00 | -1.2922572E+01 | 2.1356885E+01 |
| 7 | 24.693674 | 1.7749622E-02 | -5.3940038E-01 | 3.7528508E+00 | -2.4624976E+01 | 1.1074925E+02 | -3.5932561E+02 | 8.5583687E+02 |
| 8 | -0.46514322 | -7.2996098E-02 | 1.3129874E-01 | 5.8443983E-01 | -6.6583497E+00 | 2.9526958E+01 | -8.5052759E+01 | 1.7657881E+02 |
| 9 | -1.20266329 | 1.6519487E-02 | 2.9989219E-01 | -7.4841523E-01 | 4.1981097E+00 | -1.7080227E+01 | 4.4001795E+01 | -7.8899504E+01 |
| 10 | -3.1250433 | -1.011325E-01 | 4.211581E-01 | -1.1994295E+00 | 3.1803789E+00 | -7.3316717E+00 | 1.3109818E+01 | -1.7401078E+01 |
| 11 | -1.0017713791 | 1.1408982E-02 | -9.0007559E-01 | 1.5861335E+00 | -2.0811826E+00 | 3.0348268E+00 | -4.5479411E+00 | 5.4653183E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 6.2918264E+03 | -1.0438292E+04 | 1.2664581E+04 | -1.0950312E+04 | 6.3801242E+03 | -2.2376366E+03 | 3.555252E+02 |
| 3 | 1.2505828E+01 | -1.8307921E+00 | 1.2014556E+01 | -4.7120443E+01 | 5.2026106E+01 | -2.3107503E+01 | 3.3180389E+00 |
| 4 | 2.8491233E+03 | -4.6716518E+03 | 5.6165801E+03 | -4.8168075E+03 | 2.7792125E+03 | -9.621027E+02 | 1.5022598E+02 |
| 5 | 4.9520569E+00 | 7.3422486E-03 | 1.3099443E+01 | -1.4351927E+01 | -4.3981805E+00 | 1.2300208E+01 | -4.6803596E+00 |
| 6 | -5.1826223E+00 | -8.5798083E+00 | -8.0545716E+00 | 2.6213435E+01 | -1.8468827E+01 | 4.2806974E+00 | 4.1327603E-02 |
| 7 | -1.5031471E+03 | 1.9394055E+03 | -1.8119018E+03 | 1.1900936E+03 | -5.200828E+02 | 1.3554746E+02 | -1.5921139E+01 |
| 8 | -2.7055081E+02 | 3.0574437E+02 | -2.5201468E+02 | 1.480527E+02 | -5.9085565E+01 | 1.4410998E+01 | -1.6197166E+00 |
| 9 | 1.0357519E+02 | -1.0055225E+02 | 7.1163418E+01 | -3.5515189E+01 | 1.178766E+01 | -2.3272228E+00 | 2.0638187E-01 |
| 10 | 1.6838281E+01 | -1.1741602E+01 | 5.8126369E+00 | -1.9877495E+00 | 4.4566491E-01 | -5.8878733E-02 | 3.4729033E-03 |
| 11 | -4.7977526E+00 | 3.0217649E+00 | -1.3530272E+00 | 4.2135372E-01 | -8.6912679E-02 | 1.0682775E-02 | -5.9134165E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0158 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.22 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
