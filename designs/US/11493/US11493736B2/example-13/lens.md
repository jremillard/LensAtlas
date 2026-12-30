# Miniature camera lens, 7 elements, 4.3 mm

- lens: US11493736B2/example-13
- source: US11493736B2
- example: Example 13, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.3 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.67.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1777 | air | 0 in the patent, stop |
| 2 | 1.7164 | 0.2948 | 1.54 / 55.7 | 1 in the patent, element 1, asphere |
| 3 | 1.6023 | 0.1578 | air | 2 in the patent, asphere |
| 4 | 1.8864 | 0.5471 | 1.55 / 64.1 | 3 in the patent, element 2, asphere |
| 5 | -10.1421 | 0.1231 | air | 4 in the patent, asphere |
| 6 | 6.1582 | 0.2239 | 1.67 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | 2.7043 | 0.2098 | air | 6 in the patent, asphere |
| 8 | 6.6595 | 0.2239 | 1.54 / 55.7 | 7 in the patent, element 4, asphere |
| 9 | 7.4554 | 0.3795 | air | 8 in the patent, asphere |
| 10 | 6.9921 | 0.3984 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 13.0097 | 0.2472 | air | 10 in the patent, asphere |
| 12 | -16.3397 | 0.6423 | 1.55 / 64.1 | 11 in the patent, element 6, asphere |
| 13 | -6.1384 | 0.5392 | air | 12 in the patent, asphere |
| 14 | -3.0319 | 0.4336 | 1.54 / 55.7 | 13 in the patent, element 7, asphere |
| 15 | 27.6698 | 0.0695 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.4043 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.8749 | 6.061E-02 | -7.7787E-02 | 9.3901E-05 | 3.6553E-04 | 5.3561E-04 | 0 |
| 3 | -1.2119 | -2.1747E-02 | -4.332E-02 | -4.2909E-02 | 1.9552E-02 | 0 | 0 |
| 4 | -0.0099 | 7.7501E-04 | -6.4856E-04 | -1.0179E-03 | -2.7471E-04 | -2.7522E-04 | 0 |
| 5 | 74.0655 | -2.9914E-02 | 3.7839E-02 | 2.0532E-05 | -2.2862E-04 | -3.6972E-04 | 0 |
| 6 | -95.173 | -7.0942E-04 | -5.7049E-03 | 4.6404E-04 | 4.8621E-04 | 3.9609E-04 | 0 |
| 7 | -0.0865 | -1.1848E-03 | 1.4556E-04 | 1.8182E-03 | 1.2547E-03 | 1.8856E-04 | 0 |
| 8 | 7.1263 | -8.031E-03 | -3.2471E-02 | 2.5287E-02 | -5.5147E-03 | 0 | 0 |
| 9 | -99 | -2.5879E-02 | 1.8108E-02 | -4.0068E-02 | 3.1833E-02 | 0 | 0 |
| 10 | 27.6074 | -1.6634E-01 | 1.0434E-01 | -7.1304E-02 | 8.0478E-03 | 0 | 0 |
| 11 | 42.4454 | -1.4265E-01 | 9.0336E-02 | -5.2573E-02 | 1.0677E-02 | 0 | 0 |
| 12 | 97.692 | -2.2323E-02 | -2.8767E-02 | 9.3677E-03 | -1.3919E-02 | 5.9163E-03 | -4.7516E-04 |
| 13 | -5.5096 | 3.4779E-02 | -1.2289E-02 | -1.2979E-02 | 6.9942E-03 | -1.2191E-03 | 7.2427E-05 |
| 14 | -34.6363 | -9.1687E-02 | 1.8182E-02 | 1.4639E-03 | -8.206E-04 | 9.4541E-05 | -3.7215E-06 |
| 15 | 83.9194 | 1.7614E-02 | -5.0912E-02 | 2.106E-02 | -4.0347E-03 | 3.7079E-04 | -1.3159E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.0678 | printed | Example 13 in text.md |
| f_element1 | focal length of element 1 in air |  | -462.56 | mm | 15.2 | printed | Example 13 in text.md |
| f_element6 | focal length of element 6 in air |  | 17.62 | mm | 0.168 | printed | Example 13 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.96 | mm | 0.0258 | printed | Example 13 in text.md |
| f_element7 | focal length of element 7 in air |  | -5.07 | mm | 0.0435 | printed | Example 13 in text.md |
| f_element3 | focal length of element 3 in air |  | -7.43 | mm | 0.0594 | printed | Example 13 in text.md |
| f_element4 | focal length of element 4 in air |  | 105.82 | mm | 0.847 | printed | Example 13 in text.md |
| f_element5 | focal length of element 5 in air |  | 22.1 | mm | 0.177 | printed | Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices with two decimals only. That makes the calculated focal length 1.3 %
  short (4.246 instead of 4.3 mm). With the usual indices of these plastics, 1.546 for 1.55 and
  1.666 for 1.67, it is 4.295 mm. The focal lengths of the elements differ for the same reason.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 4.246 mm and the patent prints 4.3. The indices are printed with two
  decimals only, which explains the difference; real rays focus sharply at the printed image plane.
  The tolerance of the expected value is wide enough for this.
