# Miniature camera lens, 6 elements, 3.522 mm, f/2.2

- lens: US10830999B2/embodiment-3
- source: US10830999B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.522
- f_number: 2.2
- half_field_deg: 39.95
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.522 mm at f/2.2, with a half field of
39.95 degrees.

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
- Half field: 39.95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.669 | 0.214 | 1.661 / 20.373 | 1 in the patent, element 1, asphere |
| 3 | 1.277 | 0.048 | air | 2 in the patent, asphere |
| 4 | 1.594 | 0.467 | 1.545 / 55.987 | 3 in the patent, element 2, asphere |
| 5 | 13.022 | 0.179 | air | 4 in the patent, asphere |
| 6 | 1.984 | 0.263 | 1.545 / 55.987 | 5 in the patent, element 3, asphere |
| 7 | 2.765 | 0.325 | air | 6 in the patent, asphere |
| 8 | -5.421 | 0.357 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | -2.248 | 0.401 | air | 8 in the patent, asphere |
| 10 | -1 | 0.35 | 1.893 / 20.362 | 9 in the patent, element 5, asphere |
| 11 | -1.256 | 0.03 | air | 10 in the patent, asphere |
| 12 | 3.169 | 1.032 | 1.883 / 40.765 | 11 in the patent, element 6, asphere |
| 13 | 1.78 | 0.725 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1265 | -1.0753E-01 | 2.6534E-02 | -9.4534E-02 | -1.7056E-02 | 6.2685E-02 | 1.5562E-01 | -1.7985E-01 |
| 3 | -1.8347 | -1.2144E-01 | 1.8737E-01 | -3.2406E-01 | -2.2758E-01 | 4.533E-01 | 3.9622E-01 | -5.5153E-01 |
| 4 | 1.1858 | -1.3947E-01 | 1.6632E-01 | -2.326E-01 | -2.3168E-01 | 1.5486E-01 | 5.0382E-01 | -4.067E-01 |
| 5 | 124.94 | -2.03E-01 | 1.551E-01 | -1.1174E-01 | 8.1538E-02 | -3.0826E-02 | -1.6785E-01 | 2.1525E-01 |
| 6 | -2.8979 | -1.7324E-01 | 1.8302E-02 | -8.9731E-02 | 1.5267E-01 | 4.3495E-02 | -2.7533E-01 | 2.0871E-01 |
| 7 | -0.22103 | -7.841E-02 | -1.3452E-01 | -1.8507E-02 | 1.5497E-01 | -9.7568E-02 | -1.3019E-01 | 1.1038E-01 |
| 8 | 0 | -1.0581E-01 | -2.2074E-02 | -9.7984E-02 | -3.4261E-02 | 4.8928E-02 | 4.035E-02 | -3.3322E-02 |
| 9 | 3.1271 | -7.0903E-02 | 1.8878E-02 | 1.698E-03 | -2.2692E-02 | 1.3132E-02 | 2.5178E-02 | 1.2705E-02 |
| 10 | -4.0242 | -9.0104E-02 | -3.6147E-03 | -2.8971E-02 | 1.1703E-02 | 1.2093E-02 | -8.625E-03 | -2.925E-03 |
| 11 | -3.059 | -1.2581E-02 | -2.2531E-02 | 6.1207E-03 | 2.1594E-03 | 3.2078E-04 | 1.951E-04 | -1.3071E-04 |
| 12 | -26.204 | -1.0433E-01 | 1.6268E-02 | 5.0743E-04 | 7.9586E-05 | -4.8036E-05 | -2.5712E-05 | 5.3041E-06 |
| 13 | -10.129 | -4.6276E-02 | 9.9623E-03 | -1.8035E-03 | 1.5045E-04 | -1.8407E-06 | -6.7241E-07 | 3.5328E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.522 | mm | 0.0141 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.95 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
