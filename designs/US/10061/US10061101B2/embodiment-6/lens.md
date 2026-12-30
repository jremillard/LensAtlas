# Wide-angle lens, 6 elements, 0.74 mm, f/2.4

- lens: US10061101B2/embodiment-6
- source: US10061101B2
- example: Embodiment 6, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.74
- f_number: 2.4
- half_field_deg: 82
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Ultra-wide-angle lens
assembly". It has 6 elements and 11 aspheric surfaces. The focal length is 0.74 mm at f/2.4, with a
half field of 82 degrees.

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
- Half field: 82.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 0.4331 | 1.544 / 56.11 | element 1 |
| 2 | 0.5451 | 0.4623 | air | asphere |
| 3 | 1.4562 | 0.3 | 1.544 / 56.11 | element 2, asphere |
| 4 | 1.0149 | 0.0493 | air | asphere |
| 5 | 0.8816 | 0.6109 | 1.636 / 23.78 | element 3, asphere |
| 6 | 2.2406 | 0.1814 | air | asphere |
| 7 | infinity | 0.03 | air | stop in the patent, stop |
| 8 | 1.1281 | 0.7193 | 1.544 / 56.11 | 7 in the patent, element 4, asphere |
| 9 | -0.6332 | 0.0404 | air | 8 in the patent, asphere |
| 10 | -0.6021 | 0.3 | 1.636 / 23.78 | 9 in the patent, element 5, asphere |
| 11 | -2.9247 | 0.0463 | air | 10 in the patent, asphere |
| 12 | 0.7901 | 0.5525 | 1.544 / 56.11 | 11 in the patent, element 6, asphere |
| 13 | 6.5636 | 0.1 | air | 12 in the patent, asphere |
| 14 | infinity | 0.3 | 1.517 / 64.17 | 13 in the patent |
| 15 | infinity | 0.4765 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.2711 | -8.8292E-02 | 2.2344E-03 | -3.1766E-02 | -4.4686E-02 | 4.3867E-02 |
| 3 | 0 | -1.8545E-01 | -8.7216E-03 | 4.6941E-02 | -1.5637E-02 | -8.6189E-05 |
| 4 | -0.2984 | 3.8914E-01 | -5.6268E-01 | 2.4546E-01 | 3.1177E-01 | -5.7448E-06 |
| 5 | -0.1656 | 2.2824E-01 | -5.0384E-01 | 1.0103E+00 | -4.583E-02 | 0 |
| 6 | -13.0213 | 3.3483E-01 | 1.737E+00 | -4.0809E+00 | 7.1961E+00 | 0 |
| 8 | 0.2252 | -5.9808E-02 | -2.3435E+00 | 1.3801E+01 | -3.328E+01 | 0 |
| 9 | -0.428 | -1.0242E+00 | 2.0299E+00 | -7.8454E+00 | 2.2522E+01 | 0 |
| 10 | -0.2171 | 3.0472E-01 | -4.2934E+00 | 5.5364E+00 | 2.5216E+01 | 0 |
| 11 | -7.3855 | -3.386E-01 | 2.8147E-01 | -4.4594E-01 | 1.7858E+00 | 0 |
| 12 | -6.6397 | 1.1666E-01 | -4.6817E-01 | 2.6234E-01 | -1.6935E-01 | 5.4105E-05 |
| 13 | 33.1161 | 3.3818E-01 | -8.5313E-01 | 5.4756E-01 | -1.8769E-01 | 3.6446E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.74 | mm | 0.006 | printed | lens table of Embodiment 6 in text.md |
| f_element1 | focal length of element 1 in air |  | -1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -8.07 | mm | 0.0646 | printed | lens table of Embodiment 6 in text.md |
| f_element3 | focal length of element 3 in air |  | 1.93 | mm | 0.0154 | printed | lens table of Embodiment 6 in text.md |
| f_element4 | focal length of element 4 in air |  | 0.87 | mm | 0.00696 | printed | lens table of Embodiment 6 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.24 | mm | 0.00992 | printed | lens table of Embodiment 6 in text.md |
| f_element6 | focal length of element 6 in air |  | 1.59 | mm | 0.0127 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  1.94542), `f_element5` (calculated -1.25514). The patent means something else, or the number was
  misread.
