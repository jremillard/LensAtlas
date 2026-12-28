# Miniature camera lens, 6 elements, 3.034 mm, f/2.16

- lens: US9709775B2/example-2
- source: US9709775B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.034
- f_number: 2.16
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
3.034 mm at f/2.16, with a half field of 41 degrees.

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
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.129 | air | stop |
| 2 | 1.51385 | 0.489 | 1.54492 / 55.89 | element 1, asphere |
| 3 | 4.28784 | 0.201 | air | asphere |
| 4 | 3.04013 | 0.263 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 1.85241 | 0.176 | air | asphere |
| 6 | 7.31246 | 0.401 | 1.54492 / 55.89 | element 3, asphere |
| 7 | 22.23331 | 0.165 | air | asphere |
| 8 | -10.98351 | 0.4 | 1.54492 / 55.89 | element 4, asphere |
| 9 | -0.74798 | 0.1 | air | asphere |
| 10 | -1.43253 | 0.325 | 1.63351 / 23.63 | element 5, asphere |
| 11 | -2.01251 | 0.111 | air | asphere |
| 12 | 6.61021 | 0.275 | 1.54492 / 55.89 | element 6, asphere |
| 13 | 0.79041 | 0.4 | air | asphere |
| 14 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.477 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.63768363 | -3.6678849E-02 | 3.0835437E-01 | -9.4749695E-01 | 1.8218543E+00 | -2.174659E+00 | 2.3521836E+00 | -2.552374E+00 |
| 3 | -4.6515188 | -3.990915E-03 | -2.2288258E-01 | 4.2646045E-01 | -1.3480768E+00 | 1.5813259E+00 | -1.9517361E-01 | -1.467005E+00 |
| 4 | 5.9084607 | 3.5653426E-02 | -8.2769129E-01 | 1.5121944E+00 | -3.5074036E+00 | 3.8863977E+00 | -2.9150404E+00 | 1.5821644E+00 |
| 5 | -29.897945 | 2.8717163E-02 | -2.9280863E-02 | 1.6049743E+00 | -7.2952907E+00 | 1.3018856E+01 | -1.2457391E+01 | 6.5281496E+00 |
| 6 | -28.320533 | -5.7459708E-02 | 3.890441E-01 | -1.8537498E+00 | 3.5499103E+00 | -7.1577856E-01 | -5.4450841E+00 | 6.3294833E+00 |
| 7 | -9.334966 | -1.1289481E-01 | 6.1174362E-01 | -3.4422668E+00 | 8.399402E+00 | -1.2365894E+01 | 1.1084286E+01 | -5.6078553E+00 |
| 8 | 26.024535 | 8.6398406E-03 | -1.5016525E-01 | 4.3408801E-01 | -4.3828327E-01 | 1.6107714E-01 | -6.3686023E-02 | -4.1192953E-02 |
| 9 | -3.6322193 | 1.3385304E-01 | -3.1325016E-02 | -4.5627655E-01 | 1.8423968E+00 | -3.0898692E+00 | 2.9980463E+00 | -1.5781508E+00 |
| 10 | -7.5075494 | 2.7507054E-01 | 9.4206971E-02 | -3.8630138E-01 | 3.703726E-04 | 1.3897427E-01 | -1.269531E-02 | 1.3631137E-02 |
| 11 | -13.123974 | 1.0817988E-01 | -5.8975439E-02 | -3.3562334E-03 | 3.9388944E-02 | -7.4882781E-02 | 3.2943744E-02 | 5.7401815E-03 |
| 12 | -14.379446 | -2.1874127E-01 | -2.4604774E-01 | 3.8676516E-01 | -8.3764369E-02 | -6.59291E-02 | 3.7459973E-02 | -5.7677694E-03 |
| 13 | -5.2720944 | -1.7967109E-01 | -1.9410309E-02 | 1.6597318E-01 | -1.3679023E-01 | 3.1227258E-02 | 1.5417515E-02 | -1.0178048E-02 |

| surface | A10 |
|---|---|
| 2 | 1.2506477E+00 |
| 3 | 9.5962275E-01 |
| 4 | 2.9378747E-03 |
| 5 | -1.4321174E+00 |
| 6 | -2.1927643E+00 |
| 7 | 1.2783382E+00 |
| 8 | 3.9274039E-02 |
| 9 | 3.3405388E-01 |
| 10 | -1.5111878E-02 |
| 11 | -3.8255889E-03 |
| 12 | 2.2141173E-05 |
| 13 | 1.6498232E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.034 | mm | 0.0121 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.973 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
