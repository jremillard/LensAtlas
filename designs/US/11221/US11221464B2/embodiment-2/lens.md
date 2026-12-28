# Miniature camera lens, 6 elements, 3.605 mm, f/2.05

- lens: US11221464B2/embodiment-2
- source: US11221464B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.605
- f_number: 2.05
- half_field_deg: 42.12
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.605 mm at f/2.05, with a half field
of 42.12 degrees.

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
- Half field: 42.125 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 2.06 | 0.352 | 1.5449 / 55.93 | 1 in the patent, element 1, asphere |
| 3 | 2.276 | 0.104 | air | 2 in the patent, asphere |
| 4 | 6.575 | 0.424 | 1.5449 / 55.93 | 3 in the patent, element 2, asphere |
| 5 | -2.442 | 0.03 | air | 4 in the patent, asphere |
| 6 | 2.202 | 0.285 | 1.6713 / 19.24 | 5 in the patent, element 3, asphere |
| 7 | 1.436 | 0.453 | air | 6 in the patent, asphere |
| 8 | -18.5 | 0.228 | 1.651 / 21.51 | 7 in the patent, element 4, asphere |
| 9 | 22.025 | 0.208 | air | 8 in the patent, asphere |
| 10 | -6.166 | 0.577 | 1.5449 / 55.93 | 9 in the patent, element 5, asphere |
| 11 | -1.269 | 0.59 | air | 10 in the patent, asphere |
| 12 | -64.351 | 0.389 | 1.5449 / 55.93 | 11 in the patent, element 6, asphere |
| 13 | 1.621 | 0.719 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.06E-02 | -3.0876E-01 | 5.091E-01 | -2.8475E-03 | -1.9813E+00 | 2.916E+00 | -1.3038E+00 |
| 3 | 0 | -1.1702E-01 | -1.4391E-01 | 1.2685E-02 | -1.0849E-01 | 4.1396E-02 | 2.4038E-01 | -1.7703E-01 |
| 4 | 15.142 | -2.5805E-02 | 4.0526E-02 | 3.0361E-03 | 3.8697E-02 | -9.1234E-03 | 1.1591E-02 | -3.4181E-02 |
| 5 | 0 | 3.3027E-02 | 1.1173E-01 | -6.8683E-03 | 1.3268E-01 | -4.0215E-02 | -1.8026E-01 | 8.2009E-02 |
| 6 | -5.2858 | -9.0105E-02 | 1.5115E-01 | -1.2395E-01 | -1.7548E-02 | 1.7696E-02 | 5.9207E-02 | -4.4652E-02 |
| 7 | -5.9867 | 2.7426E-02 | -3.4435E-03 | -1.7448E-02 | 4.9939E-03 | 0 | 0 | 0 |
| 8 | 0 | -1.1447E-01 | 4.5532E-02 | 3.4212E-02 | -1.7567E-02 | 0 | 0 | 0 |
| 9 | 0 | -1.1414E-01 | 3.822E-02 | -1.8884E-02 | 1.2312E-02 | -1.4028E-03 | -1.8404E-04 | 3.3098E-04 |
| 10 | -3.606 | 7.0614E-03 | -1.6017E-02 | 2.7713E-02 | -2.7616E-02 | 1.1097E-02 | -4.4386E-04 | -4.0409E-04 |
| 11 | -3.3444 | -5.7436E-02 | 3.1655E-02 | 1.3161E-02 | -7.6962E-03 | 8.942E-04 | 1.0894E-04 | -4.3004E-05 |
| 12 | 0 | -1.0168E-01 | 3.1553E-02 | -5.0807E-03 | 4.6965E-04 | -3.0303E-06 | -2.2471E-06 | -2.7971E-08 |
| 13 | -6.7453 | -6.4833E-02 | 1.9992E-02 | -4.5777E-03 | 5.4703E-04 | -1.2495E-05 | -4.3864E-06 | 3.4938E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.605 | mm | 0.0144 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.125 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
