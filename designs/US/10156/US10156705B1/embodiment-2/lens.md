# Miniature camera lens, 6 elements, 4.61 mm, f/2.2

- lens: US10156705B1/embodiment-2
- source: US10156705B1
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.61
- f_number: 2.2
- half_field_deg: 40.06
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.61 mm at f/2.2, with a half field of
40.06 degrees.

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
- Half field: 40.065 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.666 | 0.64 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 22.819 | 0.05 | air | 2 in the patent, asphere |
| 4 | 5.74 | 0.204 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 2.505 | 0.48 | air | 4 in the patent, asphere |
| 6 | 110.891 | 0.453 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -6.922 | 0.066 | air | 6 in the patent, asphere |
| 8 | -3.427 | 0.573 | 1.6355 / 23.97 | 7 in the patent, element 4, asphere |
| 9 | -6.851 | 0.35 | air | 8 in the patent, asphere |
| 10 | 2.889 | 0.313 | 1.713 / 53.87 | 9 in the patent, element 5, asphere |
| 11 | 7.694 | 1.019 | air | 10 in the patent, asphere |
| 12 | -1.525 | 0.35 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -8.056 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.14 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.28906 | 2.038E-03 | 1.1937E-02 | -2.5775E-02 | -1.9528E-03 | 1.9262E-03 | 1.1452E-02 | -1.3775E-02 |
| 3 | 232.32 | -7.7511E-02 | 1.0022E-01 | -7.1425E-02 | -3.4406E-02 | 1.9866E-02 | 1.1843E-02 | -8.312E-03 |
| 4 | 22.193 | -1.1034E-01 | 1.9052E-01 | -9.4865E-02 | -4.4491E-02 | 1.9441E-02 | 2.4907E-02 | -1.036E-02 |
| 5 | 4.2333 | -6.2793E-02 | 1.1939E-01 | -5.2299E-02 | -2.7428E-02 | -8.5682E-03 | 9.7476E-02 | -7.0379E-02 |
| 6 | 0 | -7.1452E-02 | -7.0859E-03 | -2.4742E-02 | -2.3265E-02 | 5.3419E-02 | 5.4912E-03 | -1.2842E-02 |
| 7 | -67.504 | -5.7828E-02 | -1.7316E-02 | 9.5155E-04 | 1.1272E-02 | -7.9788E-03 | 8.4671E-03 | -2.9243E-03 |
| 8 | -28.14 | -7.7645E-02 | 8.1057E-02 | -1.6881E-02 | -3.8783E-03 | 1.3805E-03 | -5.9326E-04 | 2.7205E-05 |
| 9 | -15.725 | -8.3036E-02 | 5.6487E-02 | -4.2166E-03 | -2.3158E-03 | -1.571E-04 | 1.4986E-04 | -7.2361E-06 |
| 10 | -0.20931 | -5.0087E-02 | -2.648E-03 | -4.5649E-04 | -1.1117E-03 | 6.8539E-04 | -1.5865E-04 | 1.1411E-05 |
| 11 | 0 | 3.0699E-02 | -3.4152E-02 | 9.1321E-03 | -1.508E-03 | 1.576E-04 | -1.0996E-05 | 1.163E-07 |
| 12 | -1.2485 | 2.5407E-02 | -1.5231E-02 | 5.8126E-03 | -9.9346E-04 | 8.9101E-05 | -4.2404E-06 | 9.1203E-08 |
| 13 | -16.063 | 3.2485E-03 | -9.2695E-03 | 2.6643E-03 | -5.0936E-04 | 5.3418E-05 | -2.674E-06 | 6.199E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.61 | mm | 0.0184 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.065 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
