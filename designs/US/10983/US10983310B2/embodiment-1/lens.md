# Miniature camera lens, 6 elements, 3.614 mm, f/2.2

- lens: US10983310B2/embodiment-1
- source: US10983310B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.614
- f_number: 2.2
- half_field_deg: 39.19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.614 mm at f/2.2, with a half field of
39.19 degrees.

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
- Half field: 39.185 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.844 | 0.215 | 1.671 / 19.243 | 1 in the patent, element 1, asphere |
| 3 | 1.33 | 0.036 | air | 2 in the patent, asphere |
| 4 | 1.415 | 0.513 | 1.545 / 55.987 | 3 in the patent, element 2, asphere |
| 5 | 6.93 | 0.134 | air | 4 in the patent, asphere |
| 6 | 1.936 | 0.23 | 1.618 / 63.334 | 5 in the patent, element 3, asphere |
| 7 | 2.295 | 0.354 | air | 6 in the patent, asphere |
| 8 | -4.498 | 0.369 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | -2.302 | 0.373 | air | 8 in the patent, asphere |
| 10 | -0.87 | 0.28 | 1.661 / 20.373 | 9 in the patent, element 5, asphere |
| 11 | -1.16 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.747 | 1.038 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 1.39 | 0.813 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.73106 | -1.098E-01 | 5.7735E-02 | -6.971E-02 | -2.4051E-02 | 3.9613E-02 | 1.1197E-01 | -1.1714E-01 |
| 3 | -2.9746 | -1.4451E-01 | 2.009E-01 | -6.4776E-02 | -3.3156E-01 | 1.6076E-01 | 5.9607E-01 | -5.1108E-01 |
| 4 | 0.97907 | -2.4568E-01 | 2.4908E-01 | -2.4215E-01 | -1.373E-01 | 1.6438E-01 | 1.7159E-01 | -2.3491E-01 |
| 5 | -350 | -1.0505E-01 | -5.5941E-03 | 2.6109E-02 | 2.3566E-02 | -6.7791E-02 | -1.0416E-01 | 1.6366E-01 |
| 6 | -3.9076 | -1.9126E-01 | 1.6579E-02 | -4.9193E-02 | 2.0213E-02 | 5.9896E-03 | -8.6034E-02 | 1.5068E-01 |
| 7 | -0.6463 | -8.8872E-02 | -1.0019E-01 | 4.5411E-02 | 9.2343E-02 | -7.7174E-02 | -1.3967E-01 | 1.2956E-01 |
| 8 | 0 | -1.5467E-01 | 3.4399E-02 | -2.265E-03 | -5.2784E-03 | 4.3272E-02 | 3.9704E-02 | -1.0927E-01 |
| 9 | 2.878 | -1.2996E-01 | 4.1631E-02 | 3.4744E-02 | -1.1891E-03 | 1.0324E-02 | 5.7704E-03 | 3.6088E-03 |
| 10 | -4.7541 | -8.6503E-02 | -8.5158E-03 | -1.1981E-02 | 5.2083E-03 | 7.5506E-04 | -2.7467E-03 | -7.0973E-04 |
| 11 | -4.0121 | 1.0822E-03 | -2.8851E-02 | 2.3119E-03 | 2.6486E-03 | 1.0969E-03 | 4.1585E-04 | -2.3251E-04 |
| 12 | -13.913 | -1.0374E-01 | 1.8196E-02 | 1.6304E-04 | -1.0335E-04 | -1.449E-05 | -8.435E-06 | 2.1082E-06 |
| 13 | -6.2215 | -4.3191E-02 | 8.7653E-03 | -1.4059E-03 | 7.5331E-05 | -4.7387E-07 | 1.0546E-07 | -2.8931E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.614 | mm | 0.0145 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.185 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
