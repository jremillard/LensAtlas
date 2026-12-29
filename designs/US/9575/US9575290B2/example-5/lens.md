# Miniature camera lens, 5 elements, 3.88 mm

- lens: US9575290B2/example-5
- source: US9575290B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.47
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.88 mm.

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
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.145 | air | stop |
| 2 | 1.26282 | 0.54 | 1.54488 / 54.87 | element 1, asphere |
| 3 | 12.50093 | 0.087 | air | asphere |
| 4 | -5.40389 | 0.238 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 6.4388 | 0.252 | air | asphere |
| 6 | 2.83132 | 0.246 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 3.52017 | 0.529 | air | asphere |
| 8 | -5.88598 | 0.435 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -11.18131 | 0.27 | air | asphere |
| 10 | 1.5189 | 0.565 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.17723 | 0.523 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.347 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.27055718 | -4.4601951E-02 | 1.1376417E+00 | -1.4178722E+01 | 1.0188787E+02 | -4.2449941E+02 | 1.0451278E+03 | -1.4225101E+03 |
| 3 | -5.1647829 | 4.9244394E-04 | -3.9974497E-01 | 2.3937403E+00 | -6.3453941E+00 | -1.9495953E-01 | 2.712883E+01 | -6.2235174E+00 |
| 4 | -10.2941894 | -7.4659272E-03 | 6.7687924E-02 | -3.060109E+00 | 2.5790525E+01 | -9.7282591E+01 | 1.77648E+02 | -5.9259471E+01 |
| 5 | 13.770566 | 1.6943044E-03 | 5.8387284E-04 | -6.110339E-01 | 3.2981703E+00 | 4.5452862E+00 | -9.5025769E+01 | 3.5752439E+02 |
| 6 | -9.2735613 | -1.2687661E-02 | 6.5600029E-02 | -3.993546E+00 | 2.7662832E+01 | -1.0746427E+02 | 2.0814027E+02 | -9.0382098E+01 |
| 7 | 4.9415628 | -2.9122381E-04 | -1.4587328E-01 | -6.8956715E-01 | 1.814715E+00 | -1.4924053E+00 | -3.6336472E+00 | 8.1074652E+00 |
| 8 | -4.7044019 | -5.6936529E-03 | 5.0800318E-01 | -2.5517961E+00 | 6.0966958E+00 | -1.0636619E+01 | 1.7045511E+01 | -2.3044653E+01 |
| 9 | -8.9648675 | -4.4392349E-04 | -2.9501452E-01 | 2.7379255E-01 | 4.8296326E-01 | -1.2425633E+00 | 9.6565405E-01 | -1.3907409E-01 |
| 10 | -10.2180006 | -4.1646185E-03 | -3.2971178E-01 | -8.58568E-02 | 7.2894575E-01 | -6.0605658E-01 | -4.4324046E-02 | 2.8772802E-01 |
| 11 | -5.5332477 | -7.7945874E-04 | -2.1034865E-01 | 1.5544808E-02 | 2.2941316E-01 | -1.2638604E-01 | -7.7875548E-02 | 7.7772829E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 7.2578015E+02 | 4.5866078E+02 | -2.6442939E+02 | -1.21654E+03 | 1.7734352E+03 | -9.4447084E+02 | 1.8055449E+02 |
| 3 | -6.7499972E+01 | -1.45897E+02 | 5.782379E+02 | -1.3291897E+02 | -1.1314946E+03 | 1.3681651E+03 | -4.8599375E+02 |
| 4 | -2.8864016E+02 | 2.6289938E+02 | 2.6941193E+02 | 2.5211392E+01 | -1.3126488E+03 | 1.5550037E+03 | -5.5625796E+02 |
| 5 | -4.3566512E+02 | -4.9986163E+02 | 1.7099641E+03 | -5.3397842E+02 | -2.4302097E+03 | 2.9692189E+03 | -1.0519779E+03 |
| 6 | -3.4607178E+02 | 5.2666223E+02 | -5.9610228E+01 | -2.0918643E+02 | -2.2760035E+02 | 4.6990557E+02 | -1.8876147E+02 |
| 7 | 6.4400287E-01 | -1.0094831E+01 | 7.1351575E-01 | 3.9420735E+00 | 9.9675544E+00 | -1.3282818E+01 | 4.0021657E+00 |
| 8 | 1.7048333E+01 | -3.3856023E-01 | -5.4118191E+00 | -2.3332002E+00 | 3.5833518E+00 | 1.5736495E+00 | -2.0991156E-01 |
| 9 | -1.2330731E-01 | -2.2127214E-01 | 3.0145203E-01 | -1.7572372E-02 | -9.9288339E-02 | 4.7756729E-02 | -2.8260394E-02 |
| 10 | -1.1429331E-01 | 1.6639582E-02 | -1.9597321E-02 | 5.657949E-03 | 5.5944102E-03 | -2.7106581E-03 | 5.2569259E-04 |
| 11 | -6.1079151E-03 | -4.3351904E-03 | -3.5192692E-03 | 1.1379277E-03 | 6.2045782E-04 | -9.745497E-05 | -3.6484632E-05 |

| surface | A17 | A18 | A19 |
|---|---|---|---|
| 2 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 |
| 8 | -3.9407997E+00 | 3.3492485E+00 | -8.5702982E-01 |
| 9 | 2.6006812E-02 | -1.1739943E-02 | 1.966195E-03 |
| 10 | -4.4515753E-04 | 2.159941E-04 | -3.12012E-05 |
| 11 | -4.16578E-05 | 2.516943E-05 | -3.53958E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.008 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
