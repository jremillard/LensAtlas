# Miniature camera lens, 5 elements, 4.137 mm

- lens: US9279957B2/example-3
- source: US9279957B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.137
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.137
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.351 | air | stop |
| 2 | 1.16356 | 0.508 | 1.544 / 55.9 | element 1, asphere |
| 3 | 12.77653 | 0.053 | air | asphere |
| 4 | 8.3663 | 0.2 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.86361 | 0.482 | air | asphere |
| 6 | -9.7163 | 0.215 | 1.634 / 23.8 | element 3, asphere |
| 7 | -9.94789 | 0.621 | air | asphere |
| 8 | -15.8501 | 0.365 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.92052 | 0.166 | air | asphere |
| 10 | -1.09965 | 0.2 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.19024 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.601 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.6145923 | 2.7924291E-01 | -5.5785213E-02 | -7.5850758E-02 | 1.5387567E-01 | 7.8745435E-02 | -1.0903667E-01 |
| 3 | -4063.7471 | -1.515151E-02 | 8.5990937E-02 | 1.9749686E-02 | 7.2639462E-02 | -1.9649917E-01 | 1.3878199E-02 |
| 4 | -1055.1664 | -7.8443143E-02 | 4.15772E-01 | -2.0934775E-01 | -4.2990276E-01 | 7.7773677E-01 | -5.2976854E-01 |
| 5 | 4.440032 | -1.4568637E-01 | 5.53139E-01 | -7.7122315E-01 | 5.44504E-01 | 3.2619409E-01 | -8.6573255E-01 |
| 6 | 8.6526194 | -2.8952538E-01 | -6.0869535E-02 | 2.9148312E-01 | 1.6556166E-01 | -6.4690724E-02 | -2.1180539E-01 |
| 7 | 44.848148 | -2.8550165E-01 | 8.4803519E-02 | -2.1646586E-02 | 1.8581169E-01 | 1.6846583E-01 | -2.2288715E-01 |
| 8 | 38.075266 | -1.1173461E-01 | 7.329746E-03 | -4.7749954E-02 | 3.3505509E-02 | 7.9572918E-04 | -2.2633586E-03 |
| 9 | -4.2952895 | 2.7084846E-02 | 2.6162253E-02 | -2.9561382E-02 | 7.5720451E-03 | 1.3317611E-04 | -1.8863793E-04 |
| 10 | -6.4482134 | 3.192775E-02 | -7.4650758E-03 | 1.6950727E-03 | -1.2148648E-04 | 3.165413E-06 | 7.1151479E-07 |
| 11 | -57.444979 | -6.113174E-02 | 6.3802384E-03 | -1.8227098E-03 | 5.2387716E-04 | -5.77912E-06 | -6.5142877E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.137 | mm | 0.0165 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
