# Miniature camera lens, 6 elements, 5.6 mm, f/1.69

- lens: US11914110B2/embodiment-3
- source: US11914110B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.6
- f_number: 1.69
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Photographic optical
system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.6 mm at f/1.69.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1867 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.79.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.2311 | 1.0293 | 1.55 / 56.1 | element 1, asphere |
| 2 | 9.9575 | 0.1158 | air | asphere |
| 3 | 7.0475 | 0.3163 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.6736 | 0.4779 | air | asphere |
| 5 | 27.8107 | 0.5283 | 1.54 / 55.7 | element 3, asphere |
| 6 | 54.3758 | 0.1952 | air | asphere |
| 7 | 21.9991 | 0.4212 | 1.67 / 20.4 | element 4, asphere |
| 8 | 23.092 | 0.4814 | air | asphere |
| 9 | 103.4419 | 0.811 | 1.55 / 56.1 | element 5, asphere |
| 10 | -2.0966 | 0.5445 | air | asphere |
| 11 | -3.3265 | 0.5348 | 1.54 / 55.7 | element 6, asphere |
| 12 | 3.1487 | 0.2584 | air | asphere |
| 13 | infinity | 0.19 | 1.52 / 64.2 |  |
| 14 | infinity | 0.796 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0.00028455 | -0.0018415 | 0.0070305 | -0.011812 | 0.01127 | -0.0064869 | 0.002206 | -0.00040991 | 3.1586e-05 |
| 2 | 0 | -0.038962 | 0.031139 | -0.012208 | -0.0039811 | 0.0087146 | -0.0058702 | 0.0021461 | -0.00042362 | 3.5426e-05 |
| 3 | 0 | -0.063514 | 0.051538 | -0.0035825 | -0.036181 | 0.047611 | -0.033413 | 0.014103 | -0.0033307 | 0.0003394 |
| 4 | 0 | -0.031107 | 0.030066 | 0.018587 | -0.06687 | 0.093919 | -0.081854 | 0.045446 | -0.014526 | 0.0020412 |
| 5 | 0 | -0.036172 | 0.0021062 | 0.013706 | -0.089816 | 0.17057 | -0.17837 | 0.10639 | -0.034057 | 0.0045319 |
| 6 | 0 | -0.075125 | 0.031859 | -0.029536 | 0.011341 | -0.0037043 | 0.00097024 | 0.00031955 | -0.00028116 | 4.7835e-05 |
| 7 | 0 | -0.11104 | 0.067344 | -0.09579 | 0.12969 | -0.12133 | 0.070317 | -0.023722 | 0.0042774 | -0.00032002 |
| 8 | 0 | -0.082078 | 0.031259 | -0.02579 | 0.025249 | -0.017216 | 0.0073954 | -0.0019019 | 0.00026867 | -1.6046e-05 |
| 9 | 0 | -0.015898 | -0.0049669 | -0.003424 | 0.0032894 | -0.0012374 | 0.00030617 | -6.8124e-05 | 1.1216e-05 | -7.8322e-07 |
| 10 | -1 | 0.04305 | -0.022919 | 0.0050019 | -0.00059588 | 0.00018852 | -3.7969e-05 | 6.5508e-07 | 4.7688e-07 | -3.3748e-08 |
| 11 | -1 | -0.015253 | -0.015956 | 0.008511 | -0.0015257 | 0.00011588 | -1.0394e-07 | -6.0884e-07 | 4.0038e-08 | -8.6204e-10 |
| 12 | -1 | -0.068582 | 0.017882 | -0.0040525 | 0.00072327 | -9.7784e-05 | 9.4565e-06 | -6.0929e-07 | 2.316e-08 | -3.8677e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.6 | mm | 0.087 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 5.03 | mm | 0.0402 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | -11.95 | mm | 0.0956 | printed | lens table of Embodiment 3 in text.md |
| f_element3 | focal length of element 3 in air |  | 105.32 | mm | 0.843 | printed | lens table of Embodiment 3 in text.md |
| f_element4 | focal length of element 4 in air |  | 603.85 | mm | 4.83 | printed | lens table of Embodiment 3 in text.md |
| f_element5 | focal length of element 5 in air |  | 3.77 | mm | 0.0302 | printed | lens table of Embodiment 3 in text.md |
| f_element6 | focal length of element 6 in air |  | -2.93 | mm | 0.0234 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.525 mm and the patent prints 5.6. The indices are printed with two
  decimals only, which explains the difference: with indices inside this rounding, the same for all
  lenses of this maker in the collection part, every printed focal length follows within about 0.2
  %.
