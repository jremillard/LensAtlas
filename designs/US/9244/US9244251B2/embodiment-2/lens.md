# Miniature camera lens, 4 elements, 1.47 mm

- lens: US9244251B2/embodiment-2
- source: US9244251B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.47
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sekonix Co., Ltd. from the patent "Wide-angle photographic lens system
enabling correction of distortion". It has 4 elements and 8 aspheric surfaces. The focal length is
1.47 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.227 | 0.38 | 1.531 / 55.8 | element 1, asphere |
| 2 | -5.132 | 0.38 | air | asphere |
| 3 | infinity | 0.11 | air | stop in the patent, stop |
| 4 | -2.724 | 0.44 | 1.531 / 55.8 | element 2, asphere |
| 5 | -0.9 | 0.08 | air | asphere |
| 6 | -1.171 | 0.71 | 1.531 / 55.8 | element 3, asphere |
| 7 | -0.577 | 0.03 | air | asphere |
| 8 | 1.132 | 0.3 | 1.6375 / 23 | element 4, asphere |
| 9 | 0.566 | 0.25 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.66212E-01 | -3.96497E-01 | 3.39714E-01 | -1.28876E-01 | -4.22447E-03 | 1.29093E-02 |
| 2 | 0 | 6.19796E-01 | -1.55445E+00 | 3.19664E+00 | -4.05064E+00 | 2.73746E+00 | -7.42394E-01 |
| 4 | 0 | -5.07239E-01 | -2.31935E+00 | 8.16324E+00 | 1.90273E+01 | -1.45861E+01 | -2.68636E+00 |
| 5 | 0 | 4.39602E-01 | 7.11464E-01 | -6.36411E+00 | 9.19286E+00 | 0 | 0 |
| 6 | 0 | 9.48467E-01 | -5.49288E-01 | 3.05827E-01 | -4.67578E-02 | 0 | 0 |
| 7 | -0.8596 | 8.52005E-01 | -2.32316E+00 | 3.36575E+00 | 5.50728E-02 | -2.63925E+00 | 1.29671E+00 |
| 8 | 0 | -6.01231E-01 | -5.10158E-01 | 1.0161E+00 | -5.52417E-01 | 0 | 0 |
| 9 | -3.3683 | -3.03349E-01 | 4.99608E-02 | 1.50044E-01 | -1.42568E-01 | 4.81963E-02 | -6.27545E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.47 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.91 | mm | 0.0153 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.51 | mm | 0.0121 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.22 | mm | 0.0178 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element1` (calculated 49.0567). The patent means something else, or the number was misread.
