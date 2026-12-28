# Miniature camera lens, 6 elements, 3.002 mm, f/2.2

- lens: US9709775B2/example-5
- source: US9709775B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.002
- f_number: 2.2
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
3.002 mm at f/2.2, with a half field of 40.3 degrees.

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
| 1 | infinity | -0.129 | air | stop |
| 2 | 1.52994 | 0.481 | 1.54492 / 55.89 | element 1, asphere |
| 3 | 5.55305 | 0.254 | air | asphere |
| 4 | 11.00085 | 0.262 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.36924 | 0.1 | air | asphere |
| 6 | 2.85627 | 0.416 | 1.54492 / 55.89 | element 3, asphere |
| 7 | 5.41383 | 0.199 | air | asphere |
| 8 | -19.04865 | 0.45 | 1.54492 / 55.89 | element 4, asphere |
| 9 | -0.90518 | 0.1 | air | asphere |
| 10 | -2.71159 | 0.365 | 1.63351 / 23.63 | element 5, asphere |
| 11 | -2.96668 | 0.1 | air | asphere |
| 12 | 4.52761 | 0.275 | 1.54492 / 55.89 | element 6, asphere |
| 13 | 0.78739 | 0.4 | air | asphere |
| 14 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.447 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.6976377 | -2.3148382E-02 | 1.5858869E-01 | -3.8696791E-01 | 1.3455817E+00 | -3.578589E+00 | 5.202208E+00 | -3.4686147E+00 |
| 3 | 0.7371847 | 1.1823386E-02 | -2.616113E-01 | 7.586605E-01 | -2.1156964E+00 | 2.2430552E+00 | 6.1693864E-02 | -2.4284013E+00 |
| 4 | -26.885072 | 3.0025616E-02 | -6.7918992E-01 | 1.4111395E+00 | -4.2811265E+00 | 7.1638941E+00 | -6.1295724E+00 | 3.7331631E-01 |
| 5 | -42.793719 | 5.5452932E-02 | -4.6284434E-01 | 2.6182431E+00 | -9.2118443E+00 | 1.7347343E+01 | -1.8760568E+01 | 1.0655077E+01 |
| 6 | -19.546396 | -6.965644E-02 | 3.6376386E-01 | -1.1722732E+00 | 1.9404018E+00 | -3.6074642E-01 | -2.6924542E+00 | 2.9985438E+00 |
| 7 | -24.26773 | -1.4702377E-01 | 9.2779496E-01 | -5.5255924E+00 | 1.6902639E+01 | -2.9666269E+01 | 3.0212412E+01 | -1.6658101E+01 |
| 8 | 27.694409 | 1.8335851E-02 | -4.5152552E-01 | 6.84868E-01 | -1.56055E-01 | -5.1751592E-02 | -1.3195191E-01 | -1.9748691E-03 |
| 9 | -3.7422177 | -1.143259E-01 | 1.5798883E-01 | -7.6592736E-01 | 2.3357449E+00 | -3.67082E+00 | 3.9282227E+00 | -2.3750912E+00 |
| 10 | -6.2977099 | -2.5161724E-02 | 1.8073674E-01 | 2.019475E-02 | -1.9650813E-01 | -7.9599266E-02 | 1.0860707E-01 | 6.3978363E-02 |
| 11 | -47.270026 | -2.5088384E-02 | -6.9346772E-03 | -4.2904036E-02 | 2.4493077E-02 | 3.7301804E-03 | 1.585938E-03 | -1.8882748E-03 |
| 12 | -12.81285 | -2.2903117E-01 | -2.8815692E-01 | 3.975858E-01 | -6.367863E-02 | -7.0842975E-02 | 3.439157E-02 | -5.2209117E-03 |
| 13 | -5.0797604 | -1.1894201E-01 | -1.6884388E-01 | 3.2597927E-01 | -1.9365904E-01 | 1.6166184E-02 | 3.2514155E-02 | -1.4861819E-02 |

| surface | A10 |
|---|---|
| 2 | 5.4746539E-01 |
| 3 | 1.3633281E+00 |
| 4 | 2.0861388E+00 |
| 5 | -2.3045209E+00 |
| 6 | -1.0369343E+00 |
| 7 | 3.8209797E+00 |
| 8 | 3.5305152E-02 |
| 9 | 5.6520515E-01 |
| 10 | -4.5123591E-02 |
| 11 | 1.0295558E-04 |
| 12 | 1.7549639E-04 |
| 13 | 2.0863763E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.002 | mm | 0.012 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.942 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
