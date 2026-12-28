# Miniature camera lens, 6 elements, 7.891 mm, f/2

- lens: US11774725B2/embodiment-1
- source: US11774725B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.891
- f_number: 2
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd. from the patent "Camera optical
lens". It has 6 elements and 12 aspheric surfaces. The focal length is 7.891 mm at f/2, with a half
field of 23.5 degrees.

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
- Half field: 23.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.045 | air | stop in the patent, stop |
| 2 | 2.191 | 1.386 | 1.5267 / 76.6 | 1 in the patent, element 1, asphere |
| 3 | -21.348 | 0.172 | air | 2 in the patent, asphere |
| 4 | -37.577 | 0.35 | 1.5661 / 37.71 | 3 in the patent, element 2, asphere |
| 5 | 12.307 | 0.406 | air | 4 in the patent, asphere |
| 6 | -4.783 | 0.35 | 1.6153 / 25.94 | 5 in the patent, element 3, asphere |
| 7 | 8.645 | 0.283 | air | 6 in the patent, asphere |
| 8 | 5.095 | 0.35 | 1.67 / 19.39 | 7 in the patent, element 4, asphere |
| 9 | 13.472 | 1.641 | air | 8 in the patent, asphere |
| 10 | 57.479 | 0.35 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | 4.998 | 0.18 | air | 10 in the patent, asphere |
| 12 | 63.176 | 0.894 | 1.6701 / 19.39 | 11 in the patent, element 6, asphere |
| 13 | -947.646 | 0.25 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.668 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.2478E-03 | 4.5667E-04 | -2.3357E-03 | 2.7593E-03 | -2.0319E-03 | 8.8211E-04 | -2.2807E-04 |
| 3 | -99 | 1.4819E-02 | -5.4749E-04 | -2.6983E-03 | 1.2525E-03 | -2.8049E-04 | 3.633E-05 | -2.7444E-06 |
| 4 | -98.331 | 3.1261E-02 | 8.351E-03 | -8.076E-03 | 5.4063E-04 | 3.7315E-03 | -2.8393E-03 | 1.0346E-03 |
| 5 | 51.344 | 7.4699E-03 | 2.4706E-02 | -3.5801E-04 | -3.1199E-02 | 4.241E-02 | -2.6463E-02 | 7.501E-03 |
| 6 | 8.2992 | -2.1082E-02 | 1.4527E-01 | -1.9118E-01 | 1.7331E-01 | -1.1172E-01 | 4.9393E-02 | -1.3703E-02 |
| 7 | -99 | -7.7233E-02 | 2.0305E-01 | -2.7631E-01 | 2.835E-01 | -2.3012E-01 | 1.3446E-01 | -5.1237E-02 |
| 8 | -3.1403 | -1.3368E-01 | 4.7162E-02 | 1.4002E-02 | -1.1188E-01 | 1.5993E-01 | -1.3344E-01 | 6.8011E-02 |
| 9 | 33.586 | -6.2422E-02 | -7.9866E-03 | 5.6015E-02 | -9.7962E-02 | 9.8192E-02 | -6.0664E-02 | 2.2719E-02 |
| 10 | 99 | -6.4884E-02 | 6.0327E-03 | -5.4991E-04 | 1.4016E-03 | -8.0118E-04 | 2.0028E-04 | -2.4909E-05 |
| 11 | 2.5898 | -7.4788E-02 | 1.4686E-02 | -1.8932E-03 | -6.295E-04 | 2.9295E-04 | -4.8995E-05 | 4.0381E-06 |
| 12 | 97.378 | -3.3898E-02 | 1.7277E-02 | -6.1887E-03 | 1.0895E-03 | -1.023E-04 | 5.4303E-06 | -1.6387E-07 |
| 13 | 99 | -3.3144E-02 | 1.0791E-02 | -2.9512E-03 | 5.9252E-04 | -1.0618E-04 | 1.5294E-05 | -1.4816E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.1882E-05 | -1.88E-06 |
| 3 | 1.114E-07 | -1.868E-09 |
| 4 | -1.8841E-04 | 1.3593E-05 |
| 5 | -2.5129E-04 | -2.1846E-04 |
| 6 | 2.0692E-03 | -1.2645E-04 |
| 7 | 1.0951E-02 | -9.6988E-04 |
| 8 | -2.0055E-02 | 2.6351E-03 |
| 9 | -4.5893E-03 | 3.7636E-04 |
| 10 | 1.5181E-06 | -3.6343E-08 |
| 11 | -1.6196E-07 | 2.5091E-09 |
| 12 | 2.6273E-09 | -1.7422E-11 |
| 13 | 8.2356E-08 | -1.9467E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.891 | mm | 0.0316 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.5 deg | 3.5 | mm | 0.07 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
