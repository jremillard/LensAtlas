# Miniature camera lens, 7 elements, 2.756 mm, f/1

- lens: US10078199B2/embodiment-2
- source: US10078199B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.756
- f_number: 1
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 2.756 mm at
f/1, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.4988 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.41249203 | 3.042 | 1.565 / 58 | element 1, asphere |
| 2 | 6.586358416 | 2.365 | air | asphere |
| 3 | 18.46578026 | 0.985 | 1.565 / 58 | element 2, asphere |
| 4 | 6.349922424 | 4.301 | air | asphere |
| 5 | 13.92765414 | 24.086 | 1.661 / 20.4 | element 3, asphere |
| 6 | 8.464447443 | 1 | air | asphere |
| 7 | infinity | -0.778 | air | stop |
| 8 | 10.59574021 | 2.933 | 1.565 / 58 | element 4, asphere |
| 9 | -8.048610938 | 0.056 | air | asphere |
| 10 | 37.98822909 | 0.821 | 1.514 / 56.8 | element 5, asphere |
| 11 | 15.01553903 | 0.146 | air | asphere |
| 12 | 4.736016366 | 7.04 | 1.565 / 58 | element 6, asphere |
| 13 | 8.559828064 | 1.204 | air | asphere |
| 14 | 3.955652734 | 1.499 | 1.583 / 30.2 | element 7, asphere |
| 15 | 7.163997144 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 6.814651 | 1.011494E-05 | -2.880361E-07 | 9.893337E-10 | -2.698026E-11 |
| 2 | -0.4044649 | -4.240339E-04 | -2.039976E-07 | 1.655061E-08 | 3.710265E-10 |
| 3 | 1.810518 | 2.281695E-05 | -4.509313E-07 | 1.361977E-08 | 6.249133E-10 |
| 4 | -0.3249122 | 1.981622E-04 | -1.264682E-06 | -7.945038E-08 | -3.031123E-09 |
| 5 | 0.2976839 | -1.660907E-04 | 7.069433E-07 | -5.011125E-09 | 4.72374E-10 |
| 6 | -4.126956 | 8.397415E-04 | 3.113318E-05 | -4.187825E-06 | 1.070484E-07 |
| 8 | 3.557145 | 2.631122E-05 | 2.527551E-05 | -2.380965E-06 | 9.365903E-09 |
| 9 | -7.074326 | 6.727906E-05 | 2.386804E-05 | 5.198553E-07 | -2.718609E-08 |
| 10 | 41.08126 | 9.412696E-04 | -2.539142E-05 | -7.323171E-07 | -1.616325E-08 |
| 11 | -20.22664 | -1.578524E-03 | -1.053657E-05 | 1.078326E-06 | -5.315433E-08 |
| 12 | -0.9179888 | -9.873721E-04 | 8.710337E-06 | 8.722141E-07 | -3.611276E-08 |
| 13 | -24.62068 | 1.977295E-04 | -2.236006E-04 | -1.000943E-05 | 9.853105E-07 |
| 14 | -2.07854 | -6.288823E-03 | -1.613961E-04 | -2.037892E-04 | 1.899944E-05 |
| 15 | -5.474787 | -3.464733E-03 | -9.899436E-04 | 1.004753E-04 | 9.743928E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7563 | mm | 0.011 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.35 | mm | 0.115 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.593 | mm | 0.141 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 42.374 | mm | 0.339 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.557 | mm | 0.0685 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -48.745 | mm | 0.39 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.227 | mm | 0.0898 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 12.843 | mm | 0.103 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 43.2692): printed focal lengths are computed at the
  555 nm reference wavelength; the table's V=20.4 index is a d-line value (+0.006 at 555 nm
  reproduces the print).
