# Miniature camera lens, 7 elements, 6.392 mm, f/1.79

- lens: US12265280B2/embodiment-2
- source: US12265280B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.392
- f_number: 1.79
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 7 elements and 14 aspheric surfaces. The focal length is 6.392 mm at f/1.79, with a half field
of 42.5 degrees.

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
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.813 | air | stop in the patent, stop |
| 2 | 2.255 | 1.054 | 1.512 / 75.63 | 1 in the patent, element 1, asphere |
| 3 | 6.929 | 0.165 | air | 2 in the patent, asphere |
| 4 | 8.277 | 0.236 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 5.54 | 0.448 | air | 4 in the patent, asphere |
| 6 | -185.808 | 0.237 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 39.357 | 0.126 | air | 6 in the patent, asphere |
| 8 | 19.623 | 0.347 | 1.5346 / 55.69 | 7 in the patent, element 4, asphere |
| 9 | 39.246 | 0.626 | air | 8 in the patent, asphere |
| 10 | 5.487 | 0.383 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 6.442 | 0.588 | air | 10 in the patent, asphere |
| 12 | 3.591 | 0.51 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 19.973 | 0.928 | air | 12 in the patent, asphere |
| 14 | -2.157 | 0.422 | 1.5346 / 55.69 | 13 in the patent, element 7, asphere |
| 15 | -161.59 | 0.305 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.515 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.74562 | 5.8332E-03 | 8.861E-03 | -1.5938E-02 | 2.012E-02 | -1.5634E-02 | 7.5874E-03 | -2.234E-03 |
| 3 | -68.418 | 1.4994E-02 | -1.2948E-02 | 7.8524E-03 | -8.538E-04 | -2.8164E-03 | 2.4914E-03 | -1.0089E-03 |
| 4 | 21.824 | -1.578E-02 | 9.0921E-03 | -1.9619E-04 | 2.1947E-03 | -5.2357E-03 | 4.8444E-03 | -2.3314E-03 |
| 5 | 10.892 | -7.4794E-03 | 1.3189E-02 | -1.6097E-02 | 3.4891E-02 | -4.6185E-02 | 3.6604E-02 | -1.7065E-02 |
| 6 | 6.5713 | -2.3918E-02 | -1.162E-02 | 9.7011E-03 | -7.3189E-03 | 4.3952E-03 | -3.7562E-03 | 2.8481E-03 |
| 7 | 18.085 | -3.6885E-02 | 1.6443E-02 | -3.9219E-02 | 4.6635E-02 | -3.4195E-02 | 1.4713E-02 | -2.8346E-03 |
| 8 | 100.67 | -5.7544E-02 | 6.0674E-02 | -1.1012E-01 | 1.3029E-01 | -1.0373E-01 | 5.3146E-02 | -1.6242E-02 |
| 9 | 94.906 | -5.1473E-02 | 4.29E-02 | -5.4165E-02 | 4.8316E-02 | -3.0383E-02 | 1.2806E-02 | -3.376E-03 |
| 10 | 2.9578 | -7.3629E-02 | 4.4316E-02 | -4.4227E-02 | 3.4857E-02 | -1.9097E-02 | 6.5974E-03 | -1.3737E-03 |
| 11 | 0.082412 | -8.6013E-02 | 4.0113E-02 | -2.7029E-02 | 1.5565E-02 | -6.2684E-03 | 1.5657E-03 | -2.269E-04 |
| 12 | -1.8385 | -1.499E-02 | -3.2694E-03 | -6.7753E-04 | 1.5916E-04 | 1.8453E-05 | -6.2404E-06 | 5.7227E-07 |
| 13 | 0.80298 | 2.2156E-02 | -9.2019E-03 | -4.2062E-04 | 6.5613E-04 | -1.4884E-04 | 1.7644E-05 | -1.2079E-06 |
| 14 | -2.1827 | -1.3409E-02 | 4.7075E-03 | -3.7488E-04 | -5.0144E-06 | 2.8576E-06 | -2.1756E-07 | 8.1731E-09 |
| 15 | -197.84 | -1.9465E-02 | 5.376E-03 | -1.0691E-03 | 1.254E-04 | -8.6388E-06 | 3.5519E-07 | -8.513E-09 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.6475E-04 | -2.5376E-05 |
| 3 | 2.0882E-04 | -1.8051E-05 |
| 4 | 5.9529E-04 | -6.4155E-05 |
| 5 | 4.3412E-03 | -4.5705E-04 |
| 6 | -1.0178E-03 | 1.3133E-04 |
| 7 | 3.5067E-05 | 3.7899E-05 |
| 8 | 2.6766E-03 | -1.8322E-04 |
| 9 | 5.0186E-04 | -3.1978E-05 |
| 10 | 1.572E-04 | -7.5443E-06 |
| 11 | 1.7459E-05 | -5.5263E-07 |
| 12 | -2.327E-08 | 3.6298E-10 |
| 13 | 4.4953E-08 | -7.0059E-10 |
| 14 | -1.5899E-10 | 1.2792E-12 |
| 15 | 1.0823E-10 | -5.5101E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.392 | mm | 0.0256 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.045 | mm | 0.0484 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -25.597 | mm | 0.205 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -48.46 | mm | 0.388 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 72.781 | mm | 0.582 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 56.703 | mm | 0.454 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.922 | mm | 0.0634 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.076 | mm | 0.0326 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.5 deg | 6.015 | mm | 0.12 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -25.9014), `f_element3` (calculated -49.1136):
  computed at the patent's 550 nm 'd line', not with the listed d-line indices.
- **Doubtful value** `ih` (calculated 5.87632): not a file error; the failed/odd value is a
  ray-trace failure. A robust trace gives 5.88 at the printed half field against IH 6.015.
