# Miniature camera lens, 6 elements, 3.848 mm, f/2.03

- lens: US11209624B2/embodiment-2
- source: US11209624B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.848
- f_number: 2.03
- half_field_deg: 40.07
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.848 mm at f/2.03, with a half field
of 40.07 degrees.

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
- Half field: 40.07 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.07 | air | stop in the patent, stop |
| 2 | 1.742 | 0.244 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 1.995 | 0.082 | air | 2 in the patent, asphere |
| 4 | 2.987 | 0.667 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -4.068 | 0.024 | air | 4 in the patent, asphere |
| 6 | 3.213 | 0.22 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.672 | 0.484 | air | 6 in the patent, asphere |
| 8 | 22.376 | 0.319 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 8.643 | 0.313 | air | 8 in the patent, asphere |
| 10 | -10.444 | 0.6 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.249 | 0.43 | air | 10 in the patent, asphere |
| 12 | -7.323 | 0.464 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.597 | 0.738 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.0894 | -9.4209E-03 | -4.0264E-02 | -3.8043E-03 | -1.991E-02 | -1.5071E-02 | 2.4569E-02 | -4.8522E-03 |
| 3 | -1.4504 | -7.466E-03 | -2.9043E-02 | -3.6519E-02 | -1.3016E-02 | 1.2111E-02 | 1.4408E-02 | -5.2983E-03 |
| 4 | -0.62105 | 6.2714E-03 | 8.6324E-03 | -1.319E-02 | 4.8961E-03 | 7.3244E-03 | 2.1422E-03 | -4.2966E-03 |
| 5 | -70.099 | -5.4288E-02 | 1.1648E-03 | 1.868E-02 | -9.8224E-04 | -3.411E-03 | -4.6186E-03 | 1.1999E-03 |
| 6 | 0 | -7.8277E-02 | 4.356E-03 | 4.6269E-03 | -6.5904E-03 | 6.4047E-04 | 6.99E-03 | -4.2521E-03 |
| 7 | -8.1072 | 4.561E-02 | -8.2917E-03 | -1.9738E-02 | 1.7045E-02 | 1.05E-02 | -1.3271E-02 | 4.7825E-03 |
| 8 | 0 | -1.4537E-01 | 6.9852E-02 | 1.0292E-02 | -1.9925E-02 | -2.3489E-04 | 1.0671E-02 | -5.4422E-03 |
| 9 | 0 | -1.7465E-01 | 6.7909E-02 | -1.4547E-02 | 1.0604E-03 | 2.6144E-03 | 5.8074E-04 | -8.8816E-04 |
| 10 | 0 | -7.0912E-02 | -6.6271E-03 | 4.1406E-03 | -2.2397E-04 | -1.0828E-04 | 1.0421E-06 | -8.3671E-05 |
| 11 | -3.3728 | -3.9794E-02 | 1.3552E-02 | -9.1475E-04 | -4.0679E-04 | -2.3562E-05 | 7.5587E-06 | 6.1413E-06 |
| 12 | 0 | -1.9403E-02 | 2.8276E-03 | 2.0795E-04 | -2.9593E-06 | -3.5546E-06 | -7.4413E-07 | 9.96E-08 |
| 13 | -7.9911 | -3.0832E-02 | 5.2519E-03 | -6.4644E-04 | 1.7837E-05 | 1.7915E-06 | -8.7804E-08 | -2.2497E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.848 | mm | 0.0154 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.07 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
