# Telephoto lens, 4 elements, 9.43 mm, f/3.4

- lens: US12044824B2/example-6
- source: US12044824B2
- example: Example 6, TABLE-US-00015 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.43
- f_number: 3.4
- half_field_deg: 11.975
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by an unnamed owner from the patent "Optical lens assembly and photographing
module". It has 4 elements and 8 aspheric surfaces. The focal length is 9.43 mm at f/3.4, with a
half field of 11.975 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 3.4 (focal length divided by entrance pupil diameter).
- Half field: 11.975 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.403 | 0.686 | 1.54 / 56 | element 1, asphere |
| 2 | -17.467 | 0.101 | air | asphere |
| 3 | infinity | 0.156 | air | stop |
| 4 | 17.173 | 0.624 | 1.66 / 20.37 | element 2, asphere |
| 5 | 5.060 | 0.583 | air | asphere |
| 6 | 1.922 | 0.433 | 1.54 / 56 | element 3, asphere |
| 7 | 1.009 | 0.807 | air | asphere |
| 8 | 17.467 | 0.686 | 1.54 / 56 | element 4, asphere |
| 9 | -3.403 | 3.992 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.20 | filter or cover glass |
| 11 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.46357 | 2.0857E-04 | 1.1176E-03 | 1.8245E-04 | -6.2975E-05 | -2.2944E-05 | 2.2936E-05 | 5.7898E-06 |
| 2 | 99.774 | -4.6976E-03 | 7.4432E-03 | -2.5782E-03 | 4.3969E-04 | 1.0989E-04 | 0 | 0 |
| 4 | 68.67 | -4.9354E-03 | 5.7389E-03 | -3.3121E-03 | 2.8879E-04 | 5.4701E-05 | 0 | 0 |
| 5 | -29.247 | 2.371E-02 | 5.6531E-03 | -8.3346E-03 | 2.1383E-03 | -6.0389E-04 | -2.0421E-05 | 6.5113E-05 |
| 6 | -7.4591 | -9.294E-02 | 2.0916E-02 | 2.5437E-03 | -4.0562E-03 | 7.2016E-04 | -8.3934E-04 | 4.3033E-04 |
| 7 | -2.5918 | -6.8523E-02 | 2.9256E-02 | -1.0542E-02 | 5.2417E-03 | -1.5831E-03 | -6.3654E-04 | 3.9285E-04 |
| 8 | 99.774 | 4.6976E-03 | -7.4432E-03 | 2.5782E-03 | -4.3969E-04 | -1.0989E-04 | 0 | 0 |
| 9 | -0.46357 | -2.0857E-04 | -1.1176E-03 | -1.8245E-04 | 6.2975E-05 | 2.2944E-05 | -2.2936E-05 | -5.7898E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.43 | mm | 0.166 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.20, 1.544 for 1.54 / 56
  the focal length is 9.455 mm and the rays meet; with the printed ones it is 9.583 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
