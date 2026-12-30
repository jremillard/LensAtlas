# Camera lens, 5 elements, 3.74 mm

- lens: US11333855B2/table-26
- source: US11333855B2
- example: Table 26, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly". It has 5
elements with spherical surfaces only. The focal length is 3.74 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.3807 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5674 | 0.7763 | 1.546 / 56.11 | element 1 |
| 2 | 8.4426 | 0.0832 | air |  |
| 3 | 12.1005 | 0.25 | 1.666 / 20.37 | element 2 |
| 4 | 3.3012 | 0.2929 | air |  |
| 5 | 9.7853 | 0.4309 | 1.546 / 56.11 | element 3 |
| 6 | 3411.4325 | 0.5167 | air |  |
| 7 | 26.2478 | 0.5824 | 1.546 / 56.11 | element 4 |
| 8 | -2.2084 | 0.3273 | air |  |
| 9 | 2.0866 | 0.277 | 1.536 / 55.77 | element 5 |
| 10 | 0.8178 | 0.2561 | air |  |
| 11 | infinity | 0.21 | 1.517 / 64.17 |  |
| 12 | infinity | 0.4973 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | lens table of Table 26 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.39 | mm | 0.0271 | printed | lens table of Table 26 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.89 | mm | 0.0551 | printed | lens table of Table 26 in text.md |
| f_element3 | focal length of element 3 in air |  | 17.97 | mm | 0.144 | printed | lens table of Table 26 in text.md |
| f_element4 | focal length of element 4 in air |  | 3.76 | mm | 0.0301 | printed | lens table of Table 26 in text.md |
| f_element5 | focal length of element 5 in air |  | -2.72 | mm | 0.0218 | printed | lens table of Table 26 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
