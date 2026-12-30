# Wide-angle lens, 6 elements, 2.259 mm, f/2.2

- lens: US11808922B2/embodiment-1
- source: US11808922B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.259
- f_number: 2.2
- half_field_deg: 58.45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 2.259 mm at f/2.2, with a half field of
58.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.59 behind surface 3, as printed in the patent. The patent counts it from the front of the
  first lens: 0.814 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.455 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.814 | air | printed place of the stop |
| 2 | 22.236 | 0.224 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 3.153 | 0.678 | air | 2 in the patent, asphere |
| 4 | 4.94 | 0.67 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -2.788 | 0.145 | air | 4 in the patent, asphere |
| 6 | -30.524 | 0.23 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 8.861 | 0.149 | air | 6 in the patent, asphere |
| 8 | 2.965 | 0.501 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 3.633 | 0.254 | air | 8 in the patent, asphere |
| 10 | 4.116 | 0.632 | 1.5444 / 55.82 | 9 in the patent, element 5, asphere |
| 11 | -1.155 | 0.14 | air | 10 in the patent, asphere |
| 12 | 1.283 | 0.349 | 1.661 / 20.53 | 11 in the patent, element 6, asphere |
| 13 | 0.591 | 0.596 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.422 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 200 | 3.768E-01 | -3.0039E-01 | 2.2241E-01 | -6.0946E-02 | -5.271E-03 | -3.9727E-02 | 2.2156E-02 |
| 3 | -13.421 | 5.7786E-01 | -3.9265E-01 | 1.0391E+00 | -3.3352E+00 | 8.3763E+00 | -1.0735E+01 | 4.8368E+00 |
| 4 | -157.75 | 1.3386E-01 | -7.0366E-01 | 2.1227E+00 | -6.9864E+00 | 1.1628E+01 | -9.4842E+00 | -9.6038E-01 |
| 5 | -1.345 | -1.3026E-01 | -4.6383E-01 | 7.1423E-01 | -1.1775E+00 | 3.2394E-01 | 1.2782E+00 | -1.2069E+00 |
| 6 | 200 | 2.3187E-02 | -7.0043E-01 | 4.1054E-01 | 1.9266E+00 | -6.6262E+00 | 8.414E+00 | -3.6183E+00 |
| 7 | -168.99 | 8.8004E-02 | -5.0189E-01 | 7.2947E-01 | -6.6196E-01 | 2.9294E-01 | 8.491E-03 | -1.7742E-02 |
| 8 | -5.3109 | -1.1226E-01 | 5.5526E-02 | 1.3367E-01 | -2.5565E-01 | 2.002E-01 | -7.7556E-02 | 1.1897E-02 |
| 9 | -58.658 | -1.1196E-02 | -4.6723E-01 | 7.256E-01 | -6.2111E-01 | 3.5023E-01 | -1.137E-01 | 1.5338E-02 |
| 10 | 1.6535 | 2.7152E-01 | -4.0767E-01 | 3.4509E-01 | -2.2986E-01 | 8.3969E-02 | -1.3628E-02 | 6.9464E-04 |
| 11 | -7.7581 | 1.8397E-01 | 1.9765E-01 | -4.2073E-01 | 2.8023E-01 | -9.7478E-02 | 1.7612E-02 | -1.2819E-03 |
| 12 | -5.3515 | -1.8009E-01 | 2.8841E-02 | -6.4833E-02 | 7.9604E-02 | -4.2788E-02 | 1.0878E-02 | -1.0564E-03 |
| 13 | -3.3491 | -1.6907E-01 | 7.7868E-02 | -2.5766E-02 | 5.4543E-03 | -6.695E-04 | 3.5496E-05 | 1.3637E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.259 | mm | 0.00904 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 58.455 deg | 2.88 | mm | 0.0576 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- Corrected on 2026-12-30: the stop is 0.59 behind surface 3; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the first and the
  second lens, and the printed distance of 0.814 leads there.
