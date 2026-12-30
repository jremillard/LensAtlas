# Reproduction lens, 7 elements, 1 mm, f/3.5, magnification 1:12 to 1:2

- lens: US4273415A/example
- source: US4273415A
- example: Tables A and B in text.md
- type: reproduction lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 0.98418 to 1
- f_number: 3.5
- wavelength_um: 0.5461
- reading: AI

## Description

A lens by Schneider for reproduction and for taking pictures at close range. Two groups in front of
the diaphragm move a little to keep the picture sharp when the magnification changes. It has seven
elements. The focal length is 1 at f/3.5; the patent gives 150 mm as an example.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 0.069 behind surface 5, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d3 | d5 | d12 |
|---|---|---|---|---|---|
| 1 | 1 | 12.6001 | 0.021 | 0.13 | 0.7703248 |
| 2 | 0.99662 | 10.5976 | 0.022 | 0.129 | 0.7871458 |
| 3 | 0.99547 | 8.5948 | 0.023 | 0.127 | 0.8124665 |
| 4 | 0.99366 | 6.5913 | 0.025 | 0.124 | 0.8544566 |
| 5 | 0.98994 | 4.5907 | 0.027 | 0.117 | 0.9382705 |
| 6 | 0.98418 | 2.6021 | 0.03 | 0.106 | 1.185881 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.311 | 0.11 | 1.625 / 56.6 | element 1 |
| 2 | 7.784 | 0.084 | 1.584 / 40.6 | element 2 |
| 3 | 0.207 | d3 | air |  |
| 4 | 0.311 | 0.03 | 1.685 / 47.9 | element 3 |
| 5 | 0.498 | d5 | air |  |
| 6 | -0.912 | 0.023 | 1.685 / 47.9 | element 4 |
| 7 | -0.622 | 0.03 | air |  |
| 8 | -0.181 | 0.026 | 1.629 / 35.3 | element 5 |
| 9 | -1.243 | 0.056 | 1.67 / 48.1 | element 6 |
| 10 | -0.23 | 0.033 | air |  |
| 11 | -1.095 | 0.033 | 1.622 / 60 | element 7 |
| 12 | -0.536 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Tables A and B in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for a focal length of 1; the patent says that the real focal length may be 150 mm.
- Six settings, for magnifications of 1:12, 1:10, 1:8, 1:6, 1:4 and 1:2 (Table B). The object
  distances are calculated so that these magnifications come out; the patent does not print them.
- The patent puts the diaphragm 0.061 in front of surface 6 (d5"). The stop distance behind surface
  5 holds for the first setting.
- Radii and distances are printed with three decimals. The focal length at the first setting is
  0.997 (printed: 1), and the focal lengths of the five components agree with the printed ones
  within the rounding.
- The table was read by an AI from the text of the patent and traced before it was taken.
