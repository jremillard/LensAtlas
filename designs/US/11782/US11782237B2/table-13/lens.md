# Camera lens, 6 elements, 12.813 mm, f/2.46

- lens: US11782237B2/table-13
- source: US11782237B2
- example: Table 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.813
- f_number: 2.46
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 6
elements and 12 aspheric surfaces. The focal length is 12.813 mm at f/2.46, with a half field of 30
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.652 behind surface 9, as printed in the patent. The patent counts it from the front of the
  first lens: 3.299 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -3.299 | air | printed place of the stop |
| 2 | 10.439 | 0.89 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -8.027 | 0.03 | air | 2 in the patent, asphere |
| 4 | 8.682 | 0.441 | 1.64 / 23.54 | 3 in the patent, element 2, asphere |
| 5 | 4.844 | 0.206 | air | 4 in the patent, asphere |
| 6 | -9.074 | 0.542 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -1823.907 | 0.218 | air | 6 in the patent, asphere |
| 8 | 36.174 | 0.32 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 21.373 | 0.477 | air | 8 in the patent, asphere |
| 10 | 9.219 | 1.372 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -13.199 | 7.105 | air | 10 in the patent, asphere |
| 12 | -13.742 | 1.658 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 12.003 | 1.34 | air | 12 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.7587 | -2.6926E-03 | -4.5843E-05 | -2.0137E-04 | 7.6544E-05 | -1.5455E-05 | 8.7503E-07 | 1.8123E-07 |
| 3 | -3.2503 | 6.6547E-03 | -1.4639E-03 | 3.1547E-04 | -1.3629E-04 | 3.8104E-05 | -6.6553E-06 | 7.4471E-07 |
| 4 | -31.335 | -9.6287E-03 | -1.68E-03 | 1.97E-03 | -9.9888E-04 | 2.9047E-04 | -5.0164E-05 | 5.1325E-06 |
| 5 | -9.709 | -7.564E-03 | -2.2718E-03 | 2.2215E-03 | -1.1296E-03 | 3.502E-04 | -6.6015E-05 | 7.4188E-06 |
| 6 | 2.6204 | 3.4444E-02 | -9.822E-03 | 3.1056E-03 | -8.2513E-04 | 1.7326E-04 | -2.6991E-05 | 2.8051E-06 |
| 7 | -105 | 1.8615E-02 | -4.886E-03 | 9.9566E-04 | -5.1951E-05 | -2.2362E-05 | 4.2186E-06 | -2.352E-07 |
| 8 | -99 | -1.6511E-02 | 9.8276E-03 | -3.0454E-03 | 6.8324E-04 | -1.0575E-04 | 9.5521E-06 | -3.6583E-07 |
| 9 | -98.966 | -1.8605E-02 | 1.0348E-02 | -2.9519E-03 | 6.0613E-04 | -8.7176E-05 | 7.566E-06 | -2.9044E-07 |
| 10 | 6.3285 | -5.169E-03 | 2.1178E-03 | -4.4668E-04 | 7.6122E-05 | -9.3427E-06 | 7.2938E-07 | -3.117E-08 |
| 11 | -11.999 | 1.6365E-03 | 1.3064E-04 | 7.3858E-05 | -1.2123E-05 | 1.657E-06 | -1.1103E-07 | 2.3112E-09 |
| 12 | -4.7854 | -3.5902E-03 | 1.078E-04 | -3.0086E-06 | 1.2904E-07 | -3.307E-09 | 6.0373E-11 | -6.7828E-13 |
| 13 | -6.4119 | -2.183E-03 | 1.1057E-04 | -5.4716E-06 | 2.2951E-07 | -7.3346E-09 | 1.6443E-10 | -2.4E-12 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -3.2396E-08 | 1.5435E-09 |
| 3 | -5.0282E-08 | 1.5687E-09 |
| 4 | -2.8877E-07 | 6.9013E-09 |
| 5 | -4.5729E-07 | 1.188E-08 |
| 6 | -1.6746E-07 | 4.2514E-09 |
| 7 | 1.6576E-09 | -1.461E-19 |
| 8 | -1.0375E-10 | -2.2756E-20 |
| 9 | 4.4566E-10 | 4.2753E-21 |
| 10 | 4.2076E-10 | 6.0994E-12 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 2.0442E-14 | -7.6956E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.813 | mm | 0.0513 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.0 deg | 7.5 | mm | 0.15 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the stop is 0.652 behind surface 9; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the fourth and the
  fifth lens, and the printed distance of 3.299 leads there. At half to two thirds of the field the
  light spot is now 5.6 micrometers (rms radius); before, it was 1407.
