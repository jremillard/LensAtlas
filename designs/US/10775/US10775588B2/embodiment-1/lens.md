# Miniature camera lens, 6 elements, 4.258 mm, f/1.9

- lens: US10775588B2/embodiment-1
- source: US10775588B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.258
- f_number: 1.9
- half_field_deg: 39.52
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.258 mm at f/1.9, with a half field of
39.52 degrees.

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
- Half field: 39.515 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.29 | air | stop in the patent, stop |
| 2 | 2.025 | 0.471 | 1.7083 / 54.64 | 1 in the patent, element 1, asphere |
| 3 | 3.155 | 0.118 | air | 2 in the patent, asphere |
| 4 | 5.584 | 0.552 | 1.7055 / 70.02 | 3 in the patent, element 2, asphere |
| 5 | 46.958 | 0.037 | air | 4 in the patent, asphere |
| 6 | 6.633 | 0.227 | 1.6871 / 29.37 | 5 in the patent, element 3, asphere |
| 7 | 2.746 | 0.209 | air | 6 in the patent, asphere |
| 8 | 9.707 | 0.423 | 1.5575 / 70 | 7 in the patent, element 4, asphere |
| 9 | -12.962 | 0.443 | air | 8 in the patent, asphere |
| 10 | -4.278 | 0.479 | 1.5264 / 40 | 9 in the patent, element 5, asphere |
| 11 | -7.328 | 0.217 | air | 10 in the patent, asphere |
| 12 | 1.235 | 0.728 | 1.5047 / 51.49 | 11 in the patent, element 6, asphere |
| 13 | 1.07 | 0.585 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.581 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.15489 | -1.2240141E-02 | 5.897746E-03 | -1.2806092E-02 | 1.465376E-02 | -9.626709E-03 | 3.988341E-03 | -1.114762E-03 |
| 3 | 3.5133 | -2.1603365E-02 | -4.6154235E-02 | 3.9602873E-02 | 6.587655E-03 | -1.2838977E-02 | 3.583027E-03 | -1.445876E-03 |
| 4 | 2.6219 | 1.7672374E-02 | -3.6610715E-02 | 6.853315E-03 | 4.4218044E-02 | -2.3935885E-02 | -8.5562E-04 | 6.61157E-05 |
| 5 | 1184.7 | -1.2699665E-02 | 1.1206655E-02 | -1.2905081E-01 | 7.4105751E-02 | 1.4715735E-02 | -1.4718843E-02 | 3.43978E-04 |
| 6 | 11.505 | -1.179901E-01 | 3.682044E-03 | -3.6633064E-02 | -3.1793528E-02 | 8.6749784E-02 | -3.1251095E-02 | 1.84702E-04 |
| 7 | -20.341 | -1.2649715E-02 | 4.19978E-02 | -1.2566054E-01 | 1.9653578E-01 | -1.300763E-01 | 3.257954E-02 | 8.73445E-04 |
| 8 | -132.09 | -2.5713424E-02 | -5.018614E-03 | 6.9251021E-02 | -6.0674833E-02 | -2.103159E-03 | 2.7040193E-02 | -1.0911216E-02 |
| 9 | 51.307 | -1.460421E-02 | -7.4589519E-02 | 1.2744754E-01 | -9.7367049E-02 | 4.1686869E-02 | -7.249838E-03 | -1.06697E-04 |
| 10 | -65.633 | 9.9322416E-02 | -2.9452154E-01 | 3.9507398E-01 | -4.3773072E-01 | 3.0519705E-01 | -1.1600811E-01 | 1.803786E-02 |
| 11 | 10.726 | -1.0933452E-01 | 2.0727273E-01 | -2.6263932E-01 | 1.7463425E-01 | -6.5165962E-02 | 1.27E-02 | -9.79E-04 |
| 12 | -7.6482 | -1.0933452E-01 | 2.9083087E-02 | -3.492493E-03 | 4.03926E-05 | 4.63E-05 | 2.74E-06 | -1.01E-06 |
| 13 | -4.7079 | -1.2989778E-01 | 1.6991376E-02 | -2.696058E-03 | 1.81988E-04 | 2.28E-06 | -7.59E-07 | 9.19E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.258 | mm | 0.017 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.515 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
