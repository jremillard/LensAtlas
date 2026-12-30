# Miniature camera lens, 5 elements, 4.475 mm, f/1.84

- lens: US8908289B2/example-4
- source: US8908289B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.475
- f_number: 1.84
- half_field_deg: 26.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Image capturing lens and image
capturing apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 4.475 mm at
f/1.84, with a half field of 26.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.6545 | 0.5 | 1.9 / 20 | element 1, asphere |
| 2 | -8.3055 | 0.2 | air | asphere |
| 3 | 1.4919 | 1.429 | 1.4714 / 76.6 | element 2, asphere |
| 4 | 6050.1946 | 0.261 | air | asphere |
| 5 | infinity | 0.342 | air | stop |
| 6 | -1.8508 | 0.447 | 1.6317 / 23.3 | element 3, asphere |
| 7 | -3.2566 | 0.237 | air | asphere |
| 8 | 3.2813 | 0.545 | 1.5311 / 55.3 | element 4, asphere |
| 9 | 4.9839 | 0.55 | air | asphere |
| 10 | -18.0921 | 0.495 | 1.5311 / 55.3 | element 5, asphere |
| 11 | 3.3125 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.079 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.5475464 | 0 | 1.512196E-02 | 0 | -1.019059E-03 | 0 | 2.553857E-04 | 0 |
| 2 | -1.3942005 | 0 | 1.401337E-02 | 0 | 1.205417E-03 | 0 | -2.961151E-04 | 0 |
| 3 | -0.3669158 | -3.989033E-03 | 4.485759E-03 | -2.359619E-03 | 5.055768E-03 | 3.211784E-03 | -1.248462E-02 | 2.446631E-04 |
| 4 | 0.00000899999999993 | -1.036098E-02 | 3.795828E-03 | -1.654604E-02 | 4.14053E-04 | 5.63747E-03 | 4.074057E-03 | 4.048715E-04 |
| 6 | -0.97678998 | 0 | -2.305119E-02 | 0 | 6.084893E-02 | 0 | -2.890564E-02 | 0 |
| 7 | -1.082009 | 0 | -6.996177E-02 | 0 | 1.632452E-01 | 0 | -1.03035E-01 | 0 |
| 8 | -0.3590776 | 0 | -1.703892E-01 | 0 | 7.547818E-02 | 0 | -4.163347E-02 | 0 |
| 9 | -0.98480711 | 0 | -5.822724E-02 | 0 | -1.586336E-02 | 0 | 1.135342E-02 | 0 |
| 10 | -21.5003 | 0 | -1.4556E-01 | 0 | 5.142328E-02 | 0 | -1.183847E-03 | 0 |
| 11 | -29.10203 | 0 | -8.627565E-02 | 0 | 1.435262E-02 | 0 | -5.465677E-04 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -1.770342E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 1.179138E-04 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1.570171E-02 | -5.662444E-04 | -1.067985E-02 | 1.846282E-04 | 3.80631E-03 | 2.869195E-04 | -7.279749E-04 |
| 4 | -1.479371E-03 | 5.253782E-04 | -2.656237E-04 | -1.287676E-03 | -1.245971E-03 | 1.247911E-03 | 0 |
| 6 | -3.908266E-03 | 0 | 1.206688E-02 | 0 | 2.678633E-02 | 0 | -4.275287E-02 |
| 7 | 8.084621E-02 | 0 | -2.733276E-02 | 0 | -2.171783E-03 | 0 | 6.320633E-03 |
| 8 | 3.527204E-03 | 0 | 2.228679E-03 | 0 | 5.739936E-04 | 0 | 9.368504E-04 |
| 9 | -4.223089E-03 | 0 | -1.861781E-03 | 0 | 4.955916E-04 | 0 | 1.053079E-04 |
| 10 | -4.945904E-03 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | -3.291515E-04 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.475 | mm | 0.0179 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
