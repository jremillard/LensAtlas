# Miniature camera lens, 6 elements, 3.598 mm, f/2

- lens: US11106017B2/embodiment-1
- source: US11106017B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.598
- f_number: 2
- half_field_deg: 38.86
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising six lenses of -+++−− refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.598 mm at f/2, with a half field of 38.86 degrees.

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
- Half field: 38.86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.575 | 0.217 | 1.671 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.184 | 0.05 | air | 2 in the patent, asphere |
| 4 | 1.493 | 0.536 | 1.545 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 10.313 | 0.12 | air | 4 in the patent, asphere |
| 6 | 2.463 | 0.27 | 1.545 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | 4.015 | 0.499 | air | 6 in the patent, asphere |
| 8 | -3.859 | 0.368 | 1.702 / 41.24 | 7 in the patent, element 4, asphere |
| 9 | -2.371 | 0.334 | air | 8 in the patent, asphere |
| 10 | -0.813 | 0.252 | 1.636 / 23.97 | 9 in the patent, element 5, asphere |
| 11 | -0.993 | 0.03 | air | 10 in the patent, asphere |
| 12 | 2.847 | 0.966 | 1.713 / 53.87 | 11 in the patent, element 6, asphere |
| 13 | 1.666 | 0.748 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.191 | -1.1639E-01 | 5.8813E-02 | -7.5417E-02 | -2.5016E-02 | 6.4768E-03 | 1.3451E-01 | -9.7833E-02 |
| 3 | -2.1772 | -1.2652E-01 | 2.1471E-01 | -2.3718E-01 | -2.1214E-01 | 2.9762E-01 | 3.259E-01 | -3.5685E-01 |
| 4 | 0.83156 | -1.6241E-01 | 1.7636E-01 | -1.5167E-01 | -2.1626E-01 | 1.2721E-01 | 3.854E-01 | -2.928E-01 |
| 5 | -100 | -1.6707E-01 | 1.4101E-01 | -9.2865E-02 | 7.383E-02 | -1.6851E-02 | -1.5122E-01 | 1.9849E-01 |
| 6 | -0.94666 | -1.6431E-01 | 2.0687E-02 | -1.6444E-03 | 2.0752E-02 | -2.3771E-04 | -8.9323E-02 | 1.0365E-01 |
| 7 | 4.4223 | -5.3495E-02 | -9.1584E-02 | -2.2285E-02 | 1.1844E-01 | -1.0958E-01 | -8.0113E-02 | 9.1365E-02 |
| 8 | 0 | -1.2753E-01 | -1.2561E-03 | -9.1246E-02 | -1.836E-02 | 2.8735E-02 | -2.67E-02 | 9.3018E-03 |
| 9 | 3.2136 | -1.0504E-01 | 1.7049E-02 | 1.983E-02 | -2.7265E-02 | -3.7442E-03 | 6.1025E-03 | 1.9229E-02 |
| 10 | -3.3045 | -1.2131E-01 | 2.8738E-02 | -3.6897E-02 | -8.0996E-04 | 1.4475E-02 | -1.4663E-03 | -2.0046E-03 |
| 11 | -3.1167 | 4.4194E-03 | -3.0282E-02 | 6.8874E-03 | 1.477E-03 | 8.2775E-04 | 3.0504E-04 | -1.4323E-04 |
| 12 | -19.084 | -1.0223E-01 | 1.8198E-02 | -5.5459E-05 | 2.534E-05 | -1.445E-05 | -2.0421E-05 | 3.8008E-06 |
| 13 | -8.895 | -4.1467E-02 | 8.3241E-03 | -1.4567E-03 | 1.2276E-04 | -3.0515E-06 | -3.8166E-07 | 3.1942E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.598 | mm | 0.0144 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.86 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
