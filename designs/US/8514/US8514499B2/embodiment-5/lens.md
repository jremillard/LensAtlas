# Miniature camera lens, 6 elements, 5.44 mm, f/2.45

- lens: US8514499B2/embodiment-5
- source: US8514499B2
- example: Embodiment 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.44
- f_number: 2.45
- half_field_deg: 35.0
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.44 mm at f/2.45, with a
half field of 35.0 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.28 | air | stop |
| 2 | 2.17128 | 0.854 | 1.544 / 55.9 | element 1, asphere |
| 3 | -17.4825 | 0.095 | air | asphere |
| 4 | -12.5 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 7.9665 | 0.636 | air | asphere |
| 6 | -10.282 | 0.731 | 1.544 / 55.9 | element 3, asphere |
| 7 | -7.7243 | 0.611 | air | asphere |
| 8 | -1.25691 | 0.28 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.68581 | 0.05 | air | asphere |
| 10 | 6.1968 | 0.75 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.82273 | 0.306 | air | asphere |
| 12 | -7.1648 | 0.501 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.71743 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.571 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.164565 | -3.14167E-04 | -8.46548E-03 | 1.19636E-02 | -1.64787E-02 | 9.89954E-03 | -3.27519E-03 |
| 3 | -1 | -4.92715E-02 | 4.5761E-02 | -1.28302E-02 | -2.87535E-02 | 2.23738E-02 | -5.27815E-03 |
| 4 | -50 | -8.94354E-02 | 1.36895E-01 | -7.68917E-02 | -1.57916E-03 | 2.11225E-02 | -5.82976E-03 |
| 5 | -74.699 | -3.95349E-02 | 8.45292E-02 | -5.21843E-02 | 1.31039E-02 | 3.23546E-03 | -7.06826E-04 |
| 6 | -1 | -8.22272E-02 | -7.43663E-03 | -2.52959E-03 | 5.12519E-03 | -5.93546E-03 | 2.02286E-03 |
| 7 | -1 | -4.29025E-02 | -1.17715E-02 | 1.99724E-03 | 1.1813E-03 | -3.9685E-04 | -7.58004E-06 |
| 8 | -1.65525 | 1.47088E-01 | -1.83825E-01 | 1.22958E-01 | -5.8818E-02 | 1.67482E-02 | -2.01003E-03 |
| 9 | -0.548951 | 7.58604E-02 | -5.71037E-02 | 3.35444E-02 | -1.50888E-02 | 3.83875E-03 | -3.4732E-04 |
| 10 | -10.6498 | -9.05907E-02 | 4.26649E-02 | -1.42043E-02 | 2.05352E-03 | -1.43183E-04 | 3.68108E-06 |
| 11 | -7.90727 | -3.10295E-02 | 2.084E-03 | 6.56236E-03 | -3.28956E-03 | 5.96418E-04 | -3.85082E-05 |
| 12 | -4.78947 | -4.07921E-02 | 9.17998E-03 | -7.30836E-04 | 2.98991E-07 | 3.0775E-06 | -1.30838E-07 |
| 13 | -9.04532 | -3.00099E-02 | 5.82469E-03 | -8.85789E-04 | 7.65081E-05 | -3.5919E-06 | 6.62202E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.44 | mm | 0.0218 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
