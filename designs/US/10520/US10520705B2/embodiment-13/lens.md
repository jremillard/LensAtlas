# Miniature camera lens, 6 elements, 4.65 mm, f/1.77

- lens: US10520705B2/embodiment-13
- source: US10520705B2
- example: Embodiment 13, TABLE-US-00036 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 1.77
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.65 mm at f/1.77, with a half field of 40.9 degrees.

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
- Half field: 40.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.485 | air | stop |
| 2 | 1.78 | 0.793 | 1.543 / 56.5 | element 1, asphere |
| 3 | -626.919 | 0.045 | air | asphere |
| 4 | 407.607 | 0.245 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.026 | 0.268 | air | asphere |
| 6 | infinity | 0.19 | air |  |
| 7 | 104.187 | 0.313 | 1.584 / 28.2 | element 3, asphere |
| 8 | 14.227 | 0.21 | air | asphere |
| 9 | -97.512 | 0.257 | 1.584 / 28.2 | element 4, asphere |
| 10 | -90.617 | 0.457 | air | asphere |
| 11 | 3.027 | 0.751 | 1.53 / 55.8 | element 5, asphere |
| 12 | 95.969 | 0.778 | air | asphere |
| 13 | -40.705 | 0.43 | 1.535 / 56.3 | element 6, asphere |
| 14 | 2.23 | 0.4 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.196 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.53616 | -4.5479E-03 | 5.8514E-02 | -1.0197E-01 | 9.4332E-02 | -4.4798E-02 | 7.2895E-03 | 0 |
| 3 | 0 | -3.8493E-02 | 9.6768E-02 | -1.1127E-01 | 5.469E-02 | -1.0979E-02 | 0 | 0 |
| 4 | 90 | -2.6273E-02 | 1.3728E-01 | -1.4614E-01 | 7.6703E-02 | -1.06E-02 | -3.9661E-04 | 0 |
| 5 | 2.0476 | 7.1477E-04 | 1.1124E-01 | -1.9886E-01 | 2.6361E-01 | -1.9006E-01 | 6.3215E-02 | 0 |
| 7 | -90 | -1.0817E-01 | 6.527E-02 | -1.6441E-01 | 1.9073E-01 | -1.4248E-01 | 4.5006E-02 | 0 |
| 8 | 89.563 | -1.4455E-01 | 1.4549E-01 | -2.0559E-01 | 1.6669E-01 | -8.8401E-02 | 2.1743E-02 | 0 |
| 9 | 60 | -1.4904E-01 | 6.5288E-02 | 8.7633E-02 | -1.1786E-01 | 5.0708E-02 | -7.9864E-03 | 0 |
| 10 | -0.000000000000039284 | -1.5812E-01 | 6.562E-02 | 3.3367E-02 | -3.068E-02 | 7.0067E-03 | -1.7039E-04 | -8.6476E-05 |
| 11 | -1.8635 | -5.099E-02 | 4.2908E-03 | 9.7441E-03 | -8.351E-03 | 2.9357E-03 | -5.4181E-04 | 5.4798E-05 |
| 12 | 68.527 | 1.0945E-02 | -2.3211E-02 | 1.9106E-02 | -9.6536E-03 | 2.9137E-03 | -5.4E-04 | 6.0053E-05 |
| 13 | 32.653 | -1.9132E-01 | 9.129E-02 | -2.9055E-02 | 8.111E-03 | -1.7735E-03 | 2.5773E-04 | -2.2679E-05 |
| 14 | -4.9519 | -1.2328E-01 | 5.3645E-02 | -1.6209E-02 | 3.2863E-03 | -4.2946E-04 | 3.5421E-05 | -1.7968E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | -2.837E-06 | 5.7292E-08 |
| 12 | -3.6577E-06 | 9.3626E-08 |
| 13 | 1.0903E-06 | -2.1986E-08 |
| 14 | 5.2325E-08 | -6.9584E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.27 | mm | 0.0262 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.42 | mm | 0.0514 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -28.24 | mm | 0.226 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2163.91 | mm | 17.3 | printed | TABLE-US-00036 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.88 | mm | 0.047 | printed | TABLE-US-00036 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.94 | mm | 0.0315 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
