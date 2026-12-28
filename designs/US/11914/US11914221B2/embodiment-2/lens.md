# Miniature camera lens, 5 elements, 3.39 mm, f/2.03

- lens: US11914221B2/embodiment-2
- source: US11914221B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.39
- f_number: 2.03
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.39 mm at f/2.03, with a half field of
39.7 degrees.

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
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.229 | air | stop in the patent, stop |
| 2 | 1.34 | 0.533 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 44.266 | 0.124 | air | 2 in the patent, asphere |
| 4 | -23.376 | 0.23 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | 3.571 | 0.287 | air | 4 in the patent, asphere |
| 6 | 9.667 | 0.286 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 8.742 | 0.378 | air | 6 in the patent, asphere |
| 8 | -50.633 | 0.478 | 1.5346 / 55.69 | 7 in the patent, element 4, asphere |
| 9 | -1.31 | 0.42 | air | 8 in the patent, asphere |
| 10 | -2.951 | 0.3 | 1.5346 / 55.69 | 9 in the patent, element 5, asphere |
| 11 | 1.733 | 0.32 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.374 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.078382 | -1.404E-01 | 1.1945E+00 | -6.5616E+00 | 2.0473E+01 | -3.8247E+01 | 4.1203E+01 | -2.3369E+01 |
| 3 | 90.024 | -5.5575E-02 | -1.1793E-01 | 6.003E-01 | -1.4891E+00 | 1.3154E+00 | -4.3511E-01 | 0 |
| 4 | -90.098 | -3.7578E-02 | 2.9428E-01 | 7.0767E-01 | -5.772E+00 | 1.4411E+01 | -1.7475E+01 | 8.5131E+00 |
| 5 | 16.807 | -3.5553E-01 | 5.4051E+00 | -4.5767E+01 | 2.4748E+02 | -8.4E+02 | 1.7843E+03 | -2.3007E+03 |
| 6 | 89.999 | -3.0154E-01 | -8.3878E-01 | 1.0829E+01 | -5.9492E+01 | 1.917E+02 | -3.7748E+02 | 4.4725E+02 |
| 7 | 59.294 | -3.8566E-01 | 1.045E+00 | -4.4133E+00 | 1.1766E+01 | -1.8448E+01 | 1.5616E+01 | -4.5239E+00 |
| 8 | -90.011 | -1.0743E-02 | 1.223E-01 | -7.6476E-01 | 1.6882E+00 | -2.0916E+00 | 1.5302E+00 | -6.4791E-01 |
| 9 | -1.2472 | 2.1211E-01 | -2.9256E-01 | 2.011E-01 | 1.7135E-01 | -3.6262E-01 | 2.4376E-01 | -8.2476E-02 |
| 10 | -8.8712 | -1.7668E-01 | -1.8178E-01 | 4.6245E-01 | -3.5292E-01 | 1.4461E-01 | -3.5404E-02 | 5.1918E-03 |
| 11 | -6.7056 | -2.3636E-01 | 1.6237E-01 | -7.6722E-02 | 2.5726E-02 | -6.0282E-03 | 9.0906E-04 | -7.5922E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.144E+00 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 1.6438E+03 | -4.9894E+02 |
| 6 | -2.9152E+02 | 7.9614E+01 |
| 7 | -2.0144E+00 | 1.198E+00 |
| 8 | 1.4645E-01 | -1.3667E-02 |
| 9 | 1.4194E-02 | -9.883E-04 |
| 10 | -4.211E-04 | 1.4518E-05 |
| 11 | 2.1141E-06 | 7.4461E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.39 | mm | 0.0136 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.7 deg | 2.91 | mm | 0.0582 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
