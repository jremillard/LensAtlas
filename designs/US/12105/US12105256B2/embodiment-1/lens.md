# Miniature camera lens, 9 elements, 7.975 mm, f/1.95

- lens: US12105256B2/embodiment-1
- source: US12105256B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.975
- f_number: 1.95
- half_field_deg: 44.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 7.975 mm at f/1.95, with a
half field of 44.5 degrees.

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
- Half field: 44.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.519 | air | stop in the patent, stop |
| 2 | 3.415 | 0.539 | 1.545 / 55.81 | 1 in the patent, element 1, asphere |
| 3 | 5.28 | 0.409 | air | 2 in the patent, asphere |
| 4 | 11.983 | 0.289 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 7.438 | 0.069 | air | 4 in the patent, asphere |
| 6 | 8.47 | 0.643 | 1.545 / 55.81 | 5 in the patent, element 3, asphere |
| 7 | -13.874 | 0.048 | air | 6 in the patent, asphere |
| 8 | 8.706 | 0.344 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 11.992 | 0.112 | air | 8 in the patent, asphere |
| 10 | 10.01 | 0.221 | 1.661 / 20.53 | 9 in the patent, element 5, asphere |
| 11 | 6.897 | 0.942 | air | 10 in the patent, asphere |
| 12 | 12.808 | 0.542 | 1.661 / 20.53 | 11 in the patent, element 6, asphere |
| 13 | 9.241 | 0.506 | air | 12 in the patent, asphere |
| 14 | 6.176 | 0.599 | 1.661 / 20.53 | 13 in the patent, element 7, asphere |
| 15 | 5.144 | 0.471 | air | 14 in the patent, asphere |
| 16 | 4.344 | 1.252 | 1.545 / 55.81 | 15 in the patent, element 8, asphere |
| 17 | 8.678 | 0.83 | air | 16 in the patent, asphere |
| 18 | 53.268 | 0.593 | 1.545 / 55.81 | 17 in the patent, element 9, asphere |
| 19 | 4.259 | 0.375 | air | 18 in the patent, asphere |
| 20 | infinity | 0.21 | 1.5168 / 64.17 | 19 in the patent |
| 21 | infinity | 0.613 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.023604 | -2.3424E-03 | -2.8686E-04 | -2.8633E-04 | 9.0803E-06 | 6.4004E-05 | -4.7258E-05 | 1.4338E-05 |
| 3 | -7.8104 | 2.4012E-03 | -1.1263E-03 | -1.022E-03 | 1.0771E-03 | -6.5338E-04 | 2.2983E-04 | -4.6981E-05 |
| 4 | 11.368 | -1.6958E-02 | -7.191E-04 | 1.2868E-04 | 5.3949E-04 | -4.7023E-04 | 1.9607E-04 | -4.5309E-05 |
| 5 | -68.969 | 3.2723E-03 | -1.2895E-02 | 7.0244E-03 | -1.6167E-03 | -9.6735E-05 | 9.4765E-05 | -3.4713E-06 |
| 6 | -14.916 | -9.9896E-03 | -1.8068E-03 | -1.8891E-04 | 2.1848E-03 | -1.3887E-03 | 3.2178E-04 | -1.1633E-05 |
| 7 | 37.876 | -5.0338E-02 | 3.9022E-02 | -2.2304E-02 | 9.1784E-03 | -2.5461E-03 | 4.2516E-04 | -3.0765E-05 |
| 8 | -51.003 | -2.0751E-02 | 2.0973E-02 | -1.0508E-02 | 2.6653E-03 | -3.4933E-04 | -1.1247E-05 | 1.5311E-05 |
| 9 | -4.8972 | 2.1215E-02 | -2.2904E-02 | 1.4594E-02 | -6.8227E-03 | 1.8079E-03 | -2.3935E-04 | 8.5009E-06 |
| 10 | 14.709 | -4.4985E-03 | 1.766E-03 | -2.2068E-03 | 3.1687E-03 | -1.9924E-03 | 6.8025E-04 | -1.3382E-04 |
| 11 | 6.9017 | -1.3293E-02 | 7.2562E-03 | -3.5416E-03 | 2.075E-03 | -7.4534E-04 | 1.5143E-04 | -1.7945E-05 |
| 12 | -70.281 | -7.279E-03 | 3.0571E-04 | -1.0508E-03 | 8.091E-04 | -3.5454E-04 | 9.2503E-05 | -1.4895E-05 |
| 13 | -48.84 | -6.1832E-03 | 9.0192E-04 | -1.4657E-03 | 7.7701E-04 | -2.3164E-04 | 4.1605E-05 | -4.528E-06 |
| 14 | -42.477 | 2.7038E-03 | 3.1755E-04 | -9.5947E-04 | 3.3088E-04 | -7.6056E-05 | 1.2133E-05 | -1.2519E-06 |
| 15 | -35.14 | -2.2041E-03 | 5.3373E-04 | -9.6864E-05 | -6.1465E-05 | 2.114E-05 | -2.9889E-06 | 2.2381E-07 |
| 16 | -18.454 | 4.0306E-03 | -5.3915E-03 | 1.1979E-03 | -1.7871E-04 | 1.6509E-05 | -9.0198E-07 | 2.8599E-08 |
| 17 | -0.5531 | 7.7268E-03 | -4.6516E-03 | 7.7335E-04 | -8.0614E-05 | 5.2795E-06 | -2.1051E-07 | 4.9209E-09 |
| 18 | -98.759 | -1.7832E-02 | 1.0501E-03 | -1.9717E-06 | -2.1122E-06 | 1.0252E-07 | -2.4093E-09 | 3.1514E-11 |
| 19 | -11.609 | -1.1136E-02 | 1.1896E-04 | 7.0113E-05 | -6.022E-06 | 2.3267E-07 | -4.9007E-09 | 5.7479E-11 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.1477E-06 | 1.2726E-07 |
| 3 | 5.1253E-06 | -2.2769E-07 |
| 4 | 5.5996E-06 | -2.8777E-07 |
| 5 | -2.7904E-06 | 2.9714E-07 |
| 6 | -5.6202E-06 | 5.783E-07 |
| 7 | -9.6024E-07 | 2.0574E-07 |
| 8 | -2.7071E-06 | 1.6909E-07 |
| 9 | 1.2391E-06 | -1.0171E-07 |
| 10 | 1.4301E-05 | -6.483E-07 |
| 11 | 1.186E-06 | -3.6924E-08 |
| 12 | 1.3771E-06 | -5.7197E-08 |
| 13 | 2.7636E-07 | -7.2407E-09 |
| 14 | 7.1985E-08 | -1.7031E-09 |
| 15 | -8.7283E-09 | 1.399E-10 |
| 16 | -4.8925E-10 | 3.5053E-12 |
| 17 | -6.1681E-11 | 3.1891E-13 |
| 18 | -2.1997E-13 | 6.4122E-16 |
| 19 | -3.4993E-13 | 8.5666E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.975 | mm | 0.0319 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.5 deg | 8 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
