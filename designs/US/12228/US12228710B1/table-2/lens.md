# Wide-angle lens, 5 elements, 4.596 mm

- lens: US12228710B1/table-2
- source: US12228710B1
- example: Table 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.596
- half_field_deg: 89
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by THE INSTITUTE OF OPTICS AND ELECTRONICS, THE CHINESE ACADEMY OF SCIENCES from
the patent "Ultra-wide angle broadband polarization imaging system based on metasurface, and
detection apparatus". It has 5 elements. The focal length is 4.596 mm, with a half field of 89
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 89 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.8 | 1.517 / 64.199 | element 1 |
| 2 | 6.372 | 10.918 | air |  |
| 3 | infinity | 2.5 | 1.458 / 67.821 | element 2 |
| 4 | infinity | 0.45 | 1.768 / 72.237 | element 3 |
| 5 | infinity | 1.4 | air |  |
| 6 | infinity | 2.8 | air | stop |
| 7 | infinity | 3.6 | 1.816 / 46.549 | element 4 |
| 8 | -13.614 | 1 | air |  |
| 9 | 19 | 3.3 | 1.816 / 46.549 | element 5 |
| 10 | -45.239 | 1.5 | air |  |
| 11 | infinity | 0.475 | 1.768 / 72.237 | filter or cover glass |
| 12 | infinity | 8.018 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.596 | mm | 0.0203 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
