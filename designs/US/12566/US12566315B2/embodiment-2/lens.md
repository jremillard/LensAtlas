# Telephoto lens, 4 elements, 11.77 mm, f/3.46

- lens: US12566315B2/embodiment-2
- source: US12566315B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.77
- f_number: 3.46
- half_field_deg: 9.75
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 4
elements and 8 aspheric surfaces. The focal length is 11.77 mm at f/3.46, with a half field of 9.75
degrees.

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
- Half field: 9.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.426 | air | stop in the patent, stop |
| 2 | 3.195 | 1.503 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -14.09 | 0.1 | air | 2 in the patent, asphere |
| 4 | -6.442 | 0.998 | 1.64 / 23.54 | 3 in the patent, element 2, asphere |
| 5 | 29.81 | 1.553 | air | 4 in the patent, asphere |
| 6 | -29.179 | 0.656 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 7.564 | 0.054 | air | 6 in the patent, asphere |
| 8 | 3.451 | 1.183 | 1.661 / 20.53 | 7 in the patent, element 4, asphere |
| 9 | 3.761 | 3.842 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.951 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.82571 | -5.8435E-03 | -3.9571E-03 | 6.1007E-03 | -5.4417E-03 | 2.4167E-03 | -4.7544E-04 | -1.4308E-05 |
| 3 | -10.843 | 2.7785E-02 | -1.5124E-01 | 3.72E-01 | -4.931E-01 | 3.845E-01 | -1.8234E-01 | 5.1711E-02 |
| 4 | -33.67 | 3.0882E-02 | -1.4917E-01 | 3.7605E-01 | -5.1885E-01 | 4.2304E-01 | -2.102E-01 | 6.2566E-02 |
| 5 | -98.938 | 2.7064E-02 | -5.4051E-02 | 1.3391E-01 | -2.2818E-01 | 2.3868E-01 | -1.5369E-01 | 5.94E-02 |
| 6 | 38.74 | 8.1156E-02 | -1.5587E-01 | 3.788E-01 | -7.8733E-01 | 1.1164E+00 | -1.0295E+00 | 5.8409E-01 |
| 7 | 25.454 | 1.3737E-01 | -5.4745E-01 | 1.7164E+00 | -3.594E+00 | 4.9759E+00 | -4.4672E+00 | 2.4724E+00 |
| 8 | 0.62607 | 2.27E-02 | -3.8378E-01 | 1.3326E+00 | -2.8443E+00 | 3.9446E+00 | -3.511E+00 | 1.9167E+00 |
| 9 | -44.34 | 6.1575E-02 | -1.6122E-01 | 3.2356E-01 | -5.1576E-01 | 5.8571E-01 | -4.443E-01 | 2.1177E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.069E-05 | -2.3548E-06 |
| 3 | -8.0537E-03 | 5.2908E-04 |
| 4 | -1.0246E-02 | 7.0932E-04 |
| 5 | -1.2614E-02 | 1.1286E-03 |
| 6 | -1.8357E-01 | 2.4274E-02 |
| 7 | -7.6096E-01 | 9.9138E-02 |
| 8 | -5.8094E-01 | 7.4594E-02 |
| 9 | -5.7084E-02 | 6.6227E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.77 | mm | 0.0471 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.75 deg | 2.04 | mm | 0.0408 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
