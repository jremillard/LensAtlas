# Miniature camera lens, 6 elements, 3.739 mm, f/2.03

- lens: US11209611B2/embodiment-3
- source: US11209611B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.739
- f_number: 2.03
- half_field_deg: 40.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.739 mm at f/2.03, with a half field
of 40.85 degrees.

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
- Half field: 40.855 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.045 | air | stop in the patent, stop |
| 2 | 2.322 | 0.256 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 2.559 | 0.033 | air | 2 in the patent, asphere |
| 4 | 2.722 | 0.623 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -4.188 | 0.03 | air | 4 in the patent, asphere |
| 6 | 4.265 | 0.315 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.887 | 0.412 | air | 6 in the patent, asphere |
| 8 | -5.039 | 0.337 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | -11.59 | 0.237 | air | 8 in the patent, asphere |
| 10 | -9.267 | 0.541 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.228 | 0.609 | air | 10 in the patent, asphere |
| 12 | -14.158 | 0.338 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.592 | 0.77 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.6299 | -6.744E-02 | -1.1322E-01 | 1.11E-01 | 7.2736E-02 | -5.8727E-01 | 7.5704E-01 | -3.1344E-01 |
| 3 | -1.6751 | -9.811E-02 | -4.3004E-02 | -6.6751E-03 | -2.6977E-02 | 2.2147E-02 | 3.9799E-02 | -3.601E-02 |
| 4 | 2.6189 | 9.4172E-03 | 3.9512E-02 | -3.8203E-02 | 2.2503E-02 | 2.1026E-02 | -2.3315E-02 | 7.7384E-03 |
| 5 | -0.16514 | 6.5485E-03 | -2.1513E-02 | 5.4732E-02 | 1.0738E-03 | -8.6571E-03 | -2.0577E-02 | 2.7121E-02 |
| 6 | 0 | -1.2964E-01 | -4.4834E-02 | 4.1056E-03 | 3.5619E-04 | 1.9441E-02 | -6.7712E-03 | 7.8791E-03 |
| 7 | -6.0049 | 1.0699E-02 | -4.1255E-02 | 2.4061E-02 | 6.2012E-03 | 9.9436E-04 | -1.0523E-02 | 5.1223E-03 |
| 8 | 0.91609 | -1.2271E-01 | 8.4702E-02 | 1.0503E-02 | -1.2677E-02 | -2.9016E-03 | 1.7969E-02 | -9.9329E-03 |
| 9 | 0 | -1.8921E-01 | 3.6638E-02 | 1.0194E-02 | -1.9979E-03 | -1.8076E-03 | 1.537E-03 | 2.2296E-03 |
| 10 | -20.841 | -8.1389E-02 | -3.9155E-02 | 2.4893E-02 | 6.1354E-04 | -4.2216E-03 | -5.7701E-04 | 5.8132E-04 |
| 11 | -3.3419 | -4.5509E-02 | 2.2366E-02 | -2.2879E-03 | -1.4368E-03 | 4.4046E-04 | 3.484E-04 | -1.3832E-04 |
| 12 | 0 | -3.5491E-02 | 8.1629E-03 | -6.6433E-04 | 2.9924E-05 | -1.3414E-06 | -1.1038E-07 | 1.6189E-08 |
| 13 | -7.6595 | -3.4199E-02 | 5.8406E-03 | -7.6452E-04 | 3.8189E-05 | -2.9308E-07 | -9.6679E-08 | 1.0019E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.739 | mm | 0.015 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.855 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
