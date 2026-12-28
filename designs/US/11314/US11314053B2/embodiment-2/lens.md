# Miniature camera lens, 6 elements, 3.767 mm, f/2.02

- lens: US11314053B2/embodiment-2
- source: US11314053B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.767
- f_number: 2.02
- half_field_deg: 40.57
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.767 mm at f/2.02, with a half field
of 40.57 degrees.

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
- Half field: 40.57 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.045 | air | stop in the patent, stop |
| 2 | 2.187 | 0.405 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | -21.059 | 0.02 | air | 2 in the patent, asphere |
| 4 | -45.78 | 0.526 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -25.427 | 0.114 | air | 4 in the patent, asphere |
| 6 | 3.319 | 0.215 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 2.033 | 0.347 | air | 6 in the patent, asphere |
| 8 | 14.513 | 0.3 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 6.408 | 0.273 | air | 8 in the patent, asphere |
| 10 | -8.959 | 0.661 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.15 | 0.51 | air | 10 in the patent, asphere |
| 12 | -8.721 | 0.368 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.498 | 0.751 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.085648 | -4.8104E-02 | -1.1149E-01 | 6.4395E-02 | 1.2728E-01 | -5.8688E-01 | 6.8515E-01 | -2.5604E-01 |
| 3 | 0 | -9.4959E-03 | -7.7134E-03 | -6.1847E-02 | 4.405E-02 | -3.052E-03 | 0 | 0 |
| 4 | 0 | 9.9424E-02 | 3.5909E-02 | -1.5927E-02 | 6.4896E-03 | 9.3727E-03 | -1.7734E-02 | 7.4989E-03 |
| 5 | 0 | -2.0166E-03 | -3.3325E-02 | 1.9458E-02 | 0 | 0 | 0 | 0 |
| 6 | 0 | -1.5367E-01 | -7.8978E-03 | 1.1231E-02 | 1.3432E-02 | 4.3524E-03 | 1.8332E-02 | -1.7332E-02 |
| 7 | -7.8751 | -6.7473E-03 | -2.4681E-02 | 4.3268E-02 | -6.344E-03 | -9.4743E-04 | 4.2692E-03 | -1.2824E-03 |
| 8 | 0 | -1.6362E-01 | 8.7751E-02 | 7.7995E-03 | -2.575E-02 | -1.0075E-02 | 1.855E-02 | -7.0419E-03 |
| 9 | 0 | -1.7635E-01 | 4.9615E-02 | 3.3636E-03 | -4.2702E-03 | -3.3764E-03 | 9.525E-04 | 5.424E-04 |
| 10 | -109.26 | -5.5942E-02 | -3.9218E-02 | 2.0997E-02 | 9.5439E-04 | -4.5397E-03 | -4.478E-04 | 7.779E-04 |
| 11 | -3.4452 | -6.3113E-02 | 2.2769E-02 | -2.1839E-03 | -1.4132E-03 | 5.0734E-04 | 3.6022E-04 | -1.3887E-04 |
| 12 | 0 | -3.3303E-02 | 8.2654E-03 | -6.6166E-04 | 3.0025E-05 | -1.3285E-06 | -9.3787E-08 | 1.5224E-08 |
| 13 | -8.1829 | -3.3452E-02 | 5.9457E-03 | -7.965E-04 | 3.6058E-05 | -2.4991E-07 | -6.4563E-08 | 1.536E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.767 | mm | 0.0151 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.57 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
