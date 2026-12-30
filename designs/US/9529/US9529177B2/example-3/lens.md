# Miniature camera lens, 5 elements, 3.91 mm, f/2.39

- lens: US9529177B2/example-3
- source: US9529177B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 2.39
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.91 mm at f/2.39, with a half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.39 (focal length divided by entrance pupil diameter).
- Half field: 38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 2.1485 | 0.6718 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -2.9464 | 0.1038 | air | asphere |
| 4 | -3.8644 | 0.25 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 67.0461 | 0.6481 | air | asphere |
| 6 | -0.9819 | 0.3828 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -0.7297 | 0.1098 | air | asphere |
| 8 | -5.7341 | 0.55 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -22.1170 | 0.3071 | air | asphere |
| 10 | -3.2067 | 0.5129 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 4.5673 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.51680 / 64.20 | filter or cover glass |
| 13 | infinity | 0.4666 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.6736945 | 5.5691212E-02 | -1.1813677E+00 | 3.3705757E+00 | 3.0724403E+00 | -4.4108786E+01 | 1.1812256E+02 | -1.5452356E+02 | 1.0261556E+02 | -2.7771488E+01 |
| 3 | -9.8317369 | -1.4398494E-01 | 1.7153404E-01 | -2.66591E+00 | 1.3128732E+01 | -3.4905368E+01 | 5.4446649E+01 | -5.0083178E+01 | 2.5355073E+01 | -5.5176755E+00 |
| 4 | 11.359579 | -9.7403609E-02 | 1.5532103E+00 | -2.6890554E+00 | -5.7488144E+00 | 3.4214938E+01 | -6.8854274E+01 | 7.3186655E+01 | -4.0588481E+01 | 9.2224808E+00 |
| 5 | -11.000009 | 1.5700072E-01 | 4.7557808E-01 | -1.9544068E+00 | 5.6811847E+00 | -1.3397146E+01 | 2.2264432E+01 | -2.3593007E+01 | 1.4281209E+01 | -3.7142077E+00 |
| 6 | -1.63443532 | -2.8737317E-01 | 2.0287091E+00 | -8.1749895E+00 | 2.5128564E+01 | -5.2527822E+01 | 7.2129471E+01 | -6.1502473E+01 | 2.9263832E+01 | -5.9139974E+00 |
| 7 | -4.5284237 | -1.1025262E+00 | 2.3730234E+00 | -2.1434266E+00 | 1.5289185E+00 | -4.5347954E+00 | 1.1008287E+01 | -1.2491082E+01 | 6.729343E+00 | -1.4161463E+00 |
| 8 | 5.8254167 | -2.7430453E-02 | 2.4867637E+00 | -1.1841763E+01 | 2.7538798E+01 | -3.8337606E+01 | 3.3330205E+01 | -1.7684486E+01 | 5.2121189E+00 | -6.5097887E-01 |
| 9 | 9.000009 | -2.7271024E-01 | 3.6141825E-01 | -2.4925077E-01 | 2.7182167E-01 | -3.5920902E-01 | 2.7290731E-01 | -9.566108E-02 | 3.4256749E-03 | 4.2748545E-03 |
| 10 | -2.6986329 | 9.1815632E-02 | -2.392312E-01 | 6.5680642E-01 | -1.2831843E+00 | 1.5054535E+00 | -1.0775925E+00 | 4.6633239E-01 | -1.1223978E-01 | 1.1519649E-02 |
| 11 | 1.1059426 | 3.8702606E-03 | -1.7551223E-02 | 5.4919685E-02 | -2.5264825E-01 | 3.7772497E-01 | -2.7884123E-01 | 1.1257599E-01 | -2.3849745E-02 | 2.0724113E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
