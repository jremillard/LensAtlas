# Miniature camera lens, 4 elements, 2.967 mm, f/2.03

- lens: US11550125B2/embodiment-1
- source: US11550125B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.967
- f_number: 2.03
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.967 mm at f/2.03, with a half field
of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.045 | air | stop in the patent, stop |
| 2 | 1.565 | 0.684 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 15.553 | 0.124 | air | 2 in the patent, asphere |
| 4 | 4.058 | 0.307 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 2.714 | 0.355 | air | 4 in the patent, asphere |
| 6 | -3.501 | 0.917 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.636 | 0.05 | air | 6 in the patent, asphere |
| 8 | -153.685 | 0.402 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 0.631 | 0.5 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.359 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.6341 | 8.6109E-02 | -1.3775E-01 | 2.4361E-01 | -8.6873E-01 | 8.6892E-01 | 2.1359E+00 | -9.162E+00 |
| 3 | 80 | -3.7804E-01 | -1.3894E-01 | 1.4418E+00 | -6.5325E+00 | 2.1523E+01 | -4.4069E+01 | 5.1877E+01 |
| 4 | -44.426 | -3.2901E-01 | -2.2262E-01 | 4.8811E-01 | 6.94E-01 | 5.151E+00 | -2.6036E+01 | 4.3425E+01 |
| 5 | 5.1625 | -1.112E-01 | -4.4553E-01 | 2.3178E+00 | -7.8559E+00 | 2.2282E+01 | -4.1235E+01 | 4.5239E+01 |
| 6 | 11.97 | 7.6088E-02 | -5.1489E-02 | -7.5297E-01 | 3.4899E+00 | -9.3284E+00 | 1.5568E+01 | -1.5012E+01 |
| 7 | -4.5612 | -2.4751E-01 | 6.3121E-01 | -1.8404E+00 | 3.894E+00 | -5.4741E+00 | 4.8925E+00 | -2.6124E+00 |
| 8 | -80 | -6.2267E-02 | -3.901E-01 | 9.8214E-01 | -1.3737E+00 | 1.2142E+00 | -6.6984E-01 | 2.2301E-01 |
| 9 | -5.8537 | -1.672E-01 | 1.4037E-01 | -1.0096E-01 | 5.0739E-02 | -1.7648E-02 | 4.1563E-03 | -6.3347E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.2223E+01 | -6.0431E+00 |
| 3 | -3.2335E+01 | 8.244E+00 |
| 4 | -3.2749E+01 | 9.5215E+00 |
| 5 | -2.6885E+01 | 6.7477E+00 |
| 6 | 7.5643E+00 | -1.5385E+00 |
| 7 | 7.5397E-01 | -9.0312E-02 |
| 8 | -4.1066E-02 | 3.2192E-03 |
| 9 | 5.5618E-05 | -2.0916E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.967 | mm | 0.0119 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.1 deg | 2.297 | mm | 0.0459 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
