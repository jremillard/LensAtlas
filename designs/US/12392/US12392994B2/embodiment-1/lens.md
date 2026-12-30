# Miniature camera lens, 7 elements, 6.518 mm, f/2

- lens: US12392994B2/embodiment-1
- source: US12392994B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 6.518
- f_number: 2
- half_field_deg: 34.84
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 6.518 mm at f/2, with a half field of
34.84 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.3 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.739 | 1.21 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 16.187 | 0.241 | air | asphere |
| 3 | 5.741 | 0.325 | 1.67 / 19.39 | element 2, asphere |
| 4 | 3.214 | 0.38 | air | asphere |
| 5 | 6.88 | 0.733 | 1.5444 / 55.82 | element 3, asphere |
| 6 | -12.29 | 0.371 | air | asphere |
| 7 | -14.769 | 0.401 | 1.5661 / 37.71 | element 4, asphere |
| 8 | -41.041 | 0.398 | air | asphere |
| 9 | 8.32 | 0.545 | 1.5661 / 37.71 | element 5, asphere |
| 10 | 8.372 | 0.439 | air | asphere |
| 11 | 3.018 | 1.02 | 1.5444 / 55.82 | element 6, asphere |
| 12 | 3.567 | 0.836 | air | asphere |
| 13 | 3.386 | 0.425 | 1.5661 / 37.71 | element 7, asphere |
| 14 | 1.933 | 0.628 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.3 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.79874 | 9.1677E-05 | 4.3339E-03 | -7.6576E-03 | 8.4947E-03 | -5.958E-03 | 2.5935E-03 | -6.8051E-04 |
| 2 | 29.986 | -1.9458E-02 | 1.2852E-02 | -2.7663E-03 | -3.0382E-03 | 2.8648E-03 | -1.1371E-03 | 2.0807E-04 |
| 3 | -10.511 | -3.8379E-02 | 3.1581E-02 | -9.1462E-03 | -3.7555E-03 | 5.7034E-03 | -2.8869E-03 | 7.9006E-04 |
| 4 | -1.5527 | -1.7891E-02 | 1.8435E-02 | 7.4253E-03 | -2.7403E-02 | 3.1874E-02 | -2.1749E-02 | 9.2277E-03 |
| 5 | 15.71 | -2.7255E-02 | -2.0888E-02 | 1.4218E-02 | 8.6725E-03 | -3.6884E-02 | 3.7264E-02 | -1.8954E-02 |
| 6 | -5.4165 | 3.1179E-02 | -1.2203E-01 | 1.4163E-01 | -1.0812E-01 | 5.4706E-02 | -1.8607E-02 | 4.1348E-03 |
| 7 | 29.999 | 7.4125E-02 | -1.6763E-01 | 1.634E-01 | -9.647E-02 | 3.6841E-02 | -8.9493E-03 | 1.3188E-03 |
| 8 | 10.117 | 5.3533E-02 | -1.1172E-01 | 9.4006E-02 | -5.6223E-02 | 2.4081E-02 | -6.8645E-03 | 1.2138E-03 |
| 9 | 10.488 | 3.3448E-02 | -4.0937E-02 | 2.6454E-02 | -1.2626E-02 | 3.931E-03 | -7.6488E-04 | 8.9981E-05 |
| 10 | 7.1979 | -6.399E-02 | 2.2736E-02 | -4.5419E-04 | -3.5081E-03 | 1.454E-03 | -2.7704E-04 | 2.8383E-05 |
| 11 | -1.8018 | -7.9506E-03 | -6.5874E-03 | -1.0379E-04 | 1.4719E-04 | -3.8737E-05 | 1.5835E-05 | -2.771E-06 |
| 12 | -4.5565 | 7.143E-02 | -3.5574E-02 | 7.3111E-03 | -8.1185E-04 | 4.254E-05 | 9.9959E-07 | -3.2487E-07 |
| 13 | -11.674 | -6.1119E-02 | 1.7888E-02 | -2.3088E-03 | 1.5246E-04 | -3.586E-06 | -1.7452E-07 | 1.4934E-08 |
| 14 | -5.1117 | -4.0606E-02 | 1.2496E-02 | -2.7764E-03 | 4.2232E-04 | -4.3605E-05 | 3.0098E-06 | -1.3211E-07 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 9.59E-05 | -5.6209E-06 |
| 2 | -7.8756E-06 | -1.6336E-06 |
| 3 | -1.0631E-04 | 5.3409E-06 |
| 4 | -2.2486E-03 | 2.4552E-04 |
| 5 | 4.9634E-03 | -5.2554E-04 |
| 6 | -5.3301E-04 | 2.9859E-05 |
| 7 | -1.0589E-04 | 3.4486E-06 |
| 8 | -1.1899E-04 | 4.8914E-06 |
| 9 | -5.876E-06 | 1.6375E-07 |
| 10 | -1.5176E-06 | 3.3291E-08 |
| 11 | 2.035E-07 | -5.3983E-09 |
| 12 | 2.0592E-08 | -4.6002E-10 |
| 13 | -3.9332E-10 | 3.4015E-12 |
| 14 | 3.3111E-09 | -3.5886E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.518 | mm | 0.0261 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- As printed the lens is not sharp: the spot is 60 µm on the axis and over 0.3 mm at half the field.
  The focal lengths of all seven lenses follow from the table, so there are misprints in the
  aspheric terms. No change of a single number removes them. All numbers are as printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
