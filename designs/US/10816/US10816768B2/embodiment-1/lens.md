# Miniature camera lens, 6 elements, 3.658 mm, f/2.2

- lens: US10816768B2/embodiment-1
- source: US10816768B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.658
- f_number: 2.2
- half_field_deg: 39.26
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.658 mm at f/2.2, with a half field of
39.26 degrees.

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
- Half field: 39.255 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.806 | 0.215 | 1.893 / 20.362 | 1 in the patent, element 1, asphere |
| 3 | 1.404 | 0.035 | air | 2 in the patent, asphere |
| 4 | 1.31 | 0.494 | 1.545 / 55.987 | 3 in the patent, element 2, asphere |
| 5 | 4.961 | 0.174 | air | 4 in the patent, asphere |
| 6 | 2.482 | 0.249 | 1.661 / 20.373 | 5 in the patent, element 3, asphere |
| 7 | 2.418 | 0.305 | air | 6 in the patent, asphere |
| 8 | -6.899 | 0.496 | 1.535 / 56.093 | 7 in the patent, element 4, asphere |
| 9 | -2.231 | 0.391 | air | 8 in the patent, asphere |
| 10 | -0.9 | 0.264 | 1.661 / 20.373 | 9 in the patent, element 5, asphere |
| 11 | -1.104 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.711 | 0.869 | 1.535 / 56.093 | 11 in the patent, element 6, asphere |
| 13 | 1.183 | 0.865 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.33563 | -1.0829E-01 | 4.2588E-02 | -3.4173E-02 | -2.5781E-02 | 7.6812E-03 | 1.0175E-01 | -8.0467E-02 |
| 3 | -3.5091 | -1.6972E-01 | 1.7605E-01 | -8.3933E-03 | -2.4566E-01 | 9.9913E-02 | 4.0278E-01 | -3.4411E-01 |
| 4 | 0.55452 | -3.2488E-01 | 3.0727E-01 | -1.8167E-01 | -1.2495E-01 | 1.1867E-01 | 1.3596E-01 | -1.7689E-01 |
| 5 | -69.082 | -3.7595E-02 | -2.5261E-03 | -6.534E-02 | -2.7163E-02 | 9.5495E-02 | 1.0669E-02 | -3.4899E-02 |
| 6 | -2.6844 | -1.8764E-01 | -2.2513E-02 | -8.188E-02 | 7.0486E-02 | 1.0313E-01 | -4.8251E-02 | 1.3549E-02 |
| 7 | -1.1074 | -9.3098E-02 | -6.355E-02 | 5.8216E-02 | 8.21E-02 | -4.6447E-02 | -6.825E-02 | 8.7606E-02 |
| 8 | 0 | -8.6539E-02 | -2.4826E-03 | 2.5815E-02 | 4.0556E-03 | 3.7698E-04 | -3.4382E-03 | -1.9533E-02 |
| 9 | 2.4049 | -9.9672E-02 | 5.1204E-02 | 1.5846E-02 | 3.108E-03 | 5.4524E-03 | 2.6838E-03 | -1.9756E-03 |
| 10 | -4.2353 | -8.3675E-02 | 9.0022E-03 | 2.8826E-03 | -3.0624E-03 | -2.9051E-03 | -7.829E-04 | 1.2428E-03 |
| 11 | -3.2482 | 1.2594E-02 | -2.5507E-02 | 2.4317E-04 | 8.7015E-04 | 2.1203E-04 | 7.6306E-05 | -3.9022E-05 |
| 12 | -11.75 | -1.0206E-01 | 1.6069E-02 | 1.4004E-04 | -3.7855E-05 | 1.4821E-05 | -2.3143E-06 | -5.9468E-07 |
| 13 | -5.432 | -4.3891E-02 | 8.4725E-03 | -1.1952E-03 | 5.6671E-05 | -2.8304E-06 | 3.2572E-07 | 3.8428E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.658 | mm | 0.0146 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.255 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
