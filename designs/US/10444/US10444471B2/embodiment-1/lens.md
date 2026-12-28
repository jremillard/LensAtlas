# Miniature camera lens, 7 elements, 4.44 mm, f/1.64

- lens: US10444471B2/embodiment-1
- source: US10444471B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44
- f_number: 1.64
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image system lens assembly,
image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 4.44 mm at f/1.64, with a half field of 41.1 degrees.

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
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5 | air | stop |
| 2 | 2.12 | 0.694 | 1.545 / 56 | element 1, asphere |
| 3 | 48.561 | 0.06 | air | asphere |
| 4 | 9.556 | 0.2 | 1.614 / 26 | element 2, asphere |
| 5 | 3.15 | 0.52 | air | asphere |
| 6 | 63.33 | 0.328 | 1.669 / 19.5 | element 3, asphere |
| 7 | 177.82 | 0.334 | air | asphere |
| 8 | -12.61 | 0.788 | 1.544 / 56 | element 4, asphere |
| 9 | -2.473 | 0.054 | air | asphere |
| 10 | 2.388 | 0.201 | 1.66 / 20.4 | element 5, asphere |
| 11 | 1.784 | 0.463 | air | asphere |
| 12 | 9.877 | 0.663 | 1.584 / 28.2 | element 6, asphere |
| 13 | -12.228 | 0.665 | air | asphere |
| 14 | -113.574 | 0.389 | 1.584 / 28.2 | element 7, asphere |
| 15 | 2.13 | 0.35 | air | asphere |
| 16 | infinity | 0.1 | 1.517 / 64.2 |  |
| 17 | infinity | 0.152 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.18036 | -5.4555E-04 | 5.4218E-03 | -5.6426E-03 | 3.3211E-03 | -6.8628E-04 | 0 | 0 |
| 3 | 90 | -2.9552E-02 | 6.2024E-02 | -4.3576E-02 | 9.0875E-03 | 3.9238E-03 | -1.6358E-03 | 0 |
| 4 | -39.112 | -8.4469E-02 | 1.4725E-01 | -1.1673E-01 | 4.3431E-02 | -2.0588E-03 | -1.7913E-03 | 0 |
| 5 | -19.802 | 1.7643E-02 | 2.1179E-02 | -2.733E-03 | -1.4146E-02 | 9.9118E-03 | -9.7397E-04 | 0 |
| 6 | -90 | -6.3104E-02 | -1.7475E-02 | 2.1625E-02 | -2.7639E-02 | 1.2453E-02 | 0 | 0 |
| 7 | 90 | -5.1541E-02 | -2.3378E-03 | -2.4486E-03 | -3.2641E-03 | 3.2379E-03 | 0 | 0 |
| 8 | 53.522 | -5.7793E-03 | 2.1567E-02 | -2.3802E-02 | 7.7682E-03 | -7.0966E-04 | 0 | 0 |
| 9 | -2.245 | 1.3132E-02 | -3.3113E-03 | -3.5226E-03 | 5.4456E-04 | 4.0255E-05 | 0 | 0 |
| 10 | -17.064 | 1.2959E-02 | -1.7434E-02 | 4.273E-03 | -6.3317E-04 | 4.543E-05 | 0 | 0 |
| 11 | -8.4098 | 7.6265E-03 | -1.4463E-02 | 3.8493E-03 | -4.2592E-04 | 1.7721E-05 | 0 | 0 |
| 12 | -13.335 | 3.7445E-02 | -2.197E-02 | 4.6489E-03 | -4.8571E-04 | 2.5984E-05 | -6.4856E-07 | 6.129E-09 |
| 13 | -4.3422 | 6.1925E-02 | -2.8848E-02 | 7.4468E-03 | -1.2378E-03 | 1.3032E-04 | -7.7348E-06 | 1.9306E-07 |
| 14 | 90 | -7.1855E-02 | 1.5117E-02 | -1.1575E-03 | 3.0735E-05 | 0 | 0 | 0 |
| 15 | -6.5771 | -4.5948E-02 | 1.2092E-02 | -2.0735E-03 | 1.9598E-04 | -9.0465E-06 | 1.5929E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.44 | mm | 0.0178 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.05 | mm | 0.0324 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.75 | mm | 0.062 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 146.89 | mm | 1.18 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.31 | mm | 0.0985 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.46 | mm | 0.0757 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.57 | mm | 0.0286 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
