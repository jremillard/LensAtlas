# Miniature camera lens, 6 elements, 3.72 mm, f/1.68

- lens: US10859796B2/embodiment-9
- source: US10859796B2
- example: Embodiment 9, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.72
- f_number: 1.68
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.72 mm at f/1.68.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3458 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8333 | 0.5457 | 1.74 / 45.5 | element 1, asphere |
| 2 | 6.9467 | 0.0762 | air | asphere |
| 3 | 5.8096 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.2441 | 0.437 | air | asphere |
| 5 | 9.5092 | 0.5589 | 1.55 / 56.1 | element 3, asphere |
| 6 | -41.1238 | 0.5558 | air | asphere |
| 7 | -10.3435 | 0.4835 | 1.55 / 56.1 | element 4, asphere |
| 8 | -1.771 | 0.03 | air | asphere |
| 9 | -28.4596 | 0.35 | 1.65 / 23.5 | element 5, asphere |
| 10 | -18.2018 | 0.042 | air | asphere |
| 11 | 2.4665 | 0.33 | 1.54 / 55.7 | element 6, asphere |
| 12 | 0.9816 | 0.5538 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.3371 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.9839 | 5.4661E-02 | 2.0126E-02 | -1.0234E-01 | 1.9923E-01 | -2.1979E-01 | 1.2442E-01 | -2.9404E-02 |
| 2 | -16.7356 | -1.1236E-01 | 1.8584E-01 | -1.3845E-01 | -2.393E-02 | 1.2707E-01 | -9.0198E-02 | 1.9613E-02 |
| 3 | -48.9304 | -1.9766E-01 | 4.4557E-01 | -3.4579E-01 | -9.2077E-02 | 4.5219E-01 | -3.5421E-01 | 9.1892E-02 |
| 4 | -13.2966 | 3.3993E-02 | 1.7743E-01 | -1.7989E-01 | 1.8027E-01 | -2.6894E-01 | 3.4322E-01 | -1.5499E-01 |
| 5 | 65.9686 | -1.0733E-01 | 7.4068E-02 | -4.0322E-01 | 1.0092E+00 | -1.3669E+00 | 9.4378E-01 | -2.4627E-01 |
| 6 | -80 | -6.2493E-02 | -6.977E-02 | 1.5363E-01 | -2.9558E-01 | 3.2357E-01 | -1.8233E-01 | 4.3273E-02 |
| 7 | -40.7286 | 2.8019E-02 | 6.2693E-03 | -4.8186E-02 | 3.5442E-02 | -1.5537E-02 | 3.2405E-03 | -1.7281E-04 |
| 8 | -9.6417 | -4.552E-02 | 7.2976E-02 | -9.4583E-02 | 8.1151E-02 | -3.7846E-02 | 8.7795E-03 | -8.0679E-04 |
| 9 | -80 | 1.3842E-01 | -2.6811E-01 | 1.5291E-01 | -4.4325E-02 | 7.5135E-03 | -7.1773E-04 | 2.7922E-05 |
| 10 | -64.3454 | 1.9802E-01 | -3.5615E-01 | 2.2605E-01 | -7.714E-02 | 1.518E-02 | -1.6042E-03 | 6.9694E-05 |
| 11 | -38.7425 | -1.9383E-01 | 1.5184E-02 | 5.2852E-02 | -2.7222E-02 | 6.0493E-03 | -6.555E-04 | 2.8332E-05 |
| 12 | -6.0125 | -1.8885E-01 | 1.2297E-01 | -4.8187E-02 | 1.1149E-02 | -1.5087E-03 | 1.0826E-04 | -3.0459E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.72 | mm | 0.0149 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: A10 of surface 12 is 1.1149E-02 here, the patent prints 0.11149. As printed,
  real rays do not come together; with the corrected value they do over most of the field, and the
  other embodiments have the same sign and size there.
