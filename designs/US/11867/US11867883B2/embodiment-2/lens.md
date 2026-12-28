# Miniature camera lens, 6 elements, 3.715 mm, f/2.31

- lens: US11867883B2/embodiment-2
- source: US11867883B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.715
- f_number: 2.31
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Changzhou Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 6 elements and 12 aspheric surfaces. The focal length is 3.715 mm at f/2.31, with a
half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 1.259 | 0.505 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 18.884 | 0.06 | air | 2 in the patent, asphere |
| 4 | -6.969 | 0.2 | 1.67 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | 9.115 | 0.25 | air | 4 in the patent, asphere |
| 6 | -25.744 | 0.32 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 15.134 | 0.12 | air | 6 in the patent, asphere |
| 8 | 4.009 | 0.23 | 1.6153 / 25.94 | 7 in the patent, element 4, asphere |
| 9 | 3.722 | 0.329 | air | 8 in the patent, asphere |
| 10 | 11.284 | 0.386 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -2.821 | 0.371 | air | 10 in the patent, asphere |
| 12 | 18.912 | 0.538 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | 1.336 | 0.2 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.532 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.76035 | 4.1429E-02 | 1.4646E-01 | -9.1305E-01 | 3.8098E+00 | -9.926E+00 | 1.5349E+01 | -1.3271E+01 |
| 3 | -8.3665 | 3.966E-02 | -3.4217E-01 | 2.4895E+00 | -1.5222E+01 | 5.5135E+01 | -1.1881E+02 | 1.5E+02 |
| 4 | -92.482 | 1.6607E-01 | -5.5449E-01 | 3.5968E+00 | -1.8832E+01 | 6.5391E+01 | -1.3806E+02 | 1.7225E+02 |
| 5 | 79.553 | 1.5945E-01 | 1.3334E-01 | -2.9531E+00 | 2.1866E+01 | -9.2047E+01 | 2.47E+02 | -4.0652E+02 |
| 6 | 99.5 | -1.2771E-01 | 2.4201E-01 | -3.607E+00 | 1.9769E+01 | -7.0661E+01 | 1.6269E+02 | -2.2892E+02 |
| 7 | 31.729 | -3.4173E-01 | 1.3742E+00 | -5.6186E+00 | 1.4259E+01 | -2.3593E+01 | 2.2443E+01 | -7.9653E+00 |
| 8 | 14.6 | -6.8019E-01 | 1.8864E+00 | -5.071E+00 | 1.0582E+01 | -1.7123E+01 | 1.988E+01 | -1.577E+01 |
| 9 | 5.0058 | -5.6875E-01 | 1.1415E+00 | -2.4568E+00 | 4.4786E+00 | -6.194E+00 | 5.9837E+00 | -3.7261E+00 |
| 10 | -46.841 | -9.9161E-02 | -1.8697E-01 | 8.7897E-01 | -2.245E+00 | 3.2269E+00 | -2.8854E+00 | 1.5463E+00 |
| 11 | -5.2547 | -9.3277E-02 | 8.7294E-02 | 1.1436E-01 | -2.8614E-01 | 1.8763E-01 | -2.989E-02 | -1.6135E-02 |
| 12 | -66.051 | -6.0329E-01 | 6.6786E-01 | -4.3348E-01 | 1.8793E-01 | -5.4866E-02 | 1.059E-02 | -1.2931E-03 |
| 13 | -9.417 | -2.1809E-01 | 1.8076E-01 | -1.0152E-01 | 3.7939E-02 | -9.4793E-03 | 1.5423E-03 | -1.555E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 4.9632E+00 | -2.848E-01 |
| 3 | -1.0311E+02 | 2.99E+01 |
| 4 | -1.1655E+02 | 3.2914E+01 |
| 5 | 3.7365E+02 | -1.4516E+02 |
| 6 | 1.7738E+02 | -5.5996E+01 |
| 7 | -3.7309E+00 | 3.1085E+00 |
| 8 | 7.7935E+00 | -1.8636E+00 |
| 9 | 1.3307E+00 | -2.0564E-01 |
| 10 | -4.4014E-01 | 5.0202E-02 |
| 11 | 7.2484E-03 | -8.434E-04 |
| 12 | 9.0428E-05 | -2.7605E-06 |
| 13 | 8.8203E-06 | -2.1614E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.715 | mm | 0.0149 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 3.28 | mm | 0.0656 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
