# Miniature camera lens, 6 elements, 2.88 mm

- lens: US9423594B2/example-5
- source: US9423594B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.85
- half_field_deg: 48.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.88 mm.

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
- Half field: 48.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.9096 | 0.4 | 1.53385 / 53.84 | element 1, asphere |
| 2 | -2.5401 | 0.07 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 2.3521 | 0.97 | 1.53385 / 53.84 | element 2, asphere |
| 5 | -1.0668 | 0.07 | air | asphere |
| 6 | -1.5305 | 0.3 | 1.63351 / 23.63 | element 3, asphere |
| 7 | -7.8489 | 0.68 | air | asphere |
| 8 | -0.6546 | 0.46 | 1.53385 / 53.84 | element 4, asphere |
| 9 | -0.8231 | 0.1 | air | asphere |
| 10 | 4.0677 | 0.43 | 1.53385 / 53.84 | element 5, asphere |
| 11 | 4.4364 | 0.09 | air | asphere |
| 12 | 1.3038 | 0.49 | 1.53385 / 53.84 | element 6, asphere |
| 13 | 1.1087 | 0.4 | air | asphere |
| 14 | infinity | 0.15 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.72414065 | 5.3029831E-03 | 3.0171092E-03 | -5.015994E-03 | -6.7785265E-03 | 3.657367E-03 | 6.6336341E-03 | 4.0106227E-02 |
| 2 | -2.0000009 | 1.2807595E-03 | 1.7548288E-03 | 5.4307186E-03 | -7.9727244E-03 | -7.2095863E-02 | 7.8837308E-02 | 2.9707573E-01 |
| 4 | -21.911192 | -4.0542422E-03 | 2.7059062E-01 | -5.1472592E-01 | 4.3287143E-01 | -1.1448181E-01 | -4.8200555E-01 | 6.0505371E-01 |
| 5 | -0.13615808 | 1.5255859E-01 | -1.6995392E-02 | 1.2025847E-01 | -2.2793456E-01 | -1.0085391E-01 | 6.6260916E-02 | -1.0443011E-01 |
| 6 | -6.0690808 | 1.6588178E-01 | -1.8333646E-01 | 8.971497E-02 | -3.2396606E-01 | -1.4163554E-01 | 2.6157833E-01 | -2.4276704E-02 |
| 7 | -10.9886759 | 7.5695223E-02 | -8.3896701E-02 | 4.2748989E-01 | -9.9590634E-01 | 8.6468551E-01 | -2.4727759E-01 | -2.8671584E-02 |
| 8 | -1.56872471 | -2.6274957E-01 | 1.1145062E+00 | -3.1323307E+00 | 5.0960372E+00 | -4.2060176E+00 | 1.2419926E+00 | 4.580442E-01 |
| 9 | -1.23990487 | -1.8656113E-01 | 7.9375996E-01 | -1.7674045E+00 | 1.9875314E+00 | -9.7823717E-01 | -6.9593943E-02 | 2.7053658E-01 |
| 10 | -0.26505941 | 1.062223E-01 | -7.8923386E-02 | -1.7234094E-02 | -1.0128434E-03 | 7.6320836E-04 | 7.2753813E-04 | 1.2236531E-04 |
| 11 | -0.16901763 | 1.9967192E-02 | -2.6783706E-02 | -6.0221716E-03 | -2.6656139E-03 | -1.004147E-03 | -3.3642088E-04 | 5.2870729E-05 |
| 12 | -1.92745322 | 2.0586163E-02 | -5.2595791E-01 | 4.7324917E-01 | -1.3942886E-01 | -4.0941457E-02 | 4.2426512E-02 | -1.1319902E-02 |
| 13 | -7.8535211 | 1.0782151E-01 | -2.4425677E-01 | 1.2055679E-01 | 3.0130206E-02 | -6.0162165E-02 | 2.7425259E-02 | -5.5880227E-03 |

| surface | A10 |
|---|---|
| 1 | -3.1511012E-02 |
| 2 | -2.6618004E-01 |
| 4 | -2.0564397E-01 |
| 5 | 2.6036557E-01 |
| 6 | 1.0486104E-01 |
| 7 | 5.8489717E-03 |
| 8 | -2.8899158E-01 |
| 9 | -6.32474E-02 |
| 10 | -8.5197587E-04 |
| 11 | 2.4470647E-04 |
| 12 | 1.033898E-03 |
| 13 | 4.2772065E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.95 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
