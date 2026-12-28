# Miniature camera lens, 7 elements, 4.65 mm, f/2.15

- lens: US9671591B2/embodiment-2
- source: US9671591B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 2.15
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 4.65 mm at f/2.15, with a half field of 40.4 degrees.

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
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 2.96 | 0.42 | 1.514 / 56.8 | element 1, asphere |
| 3 | 3.307 | 0.084 | air | asphere |
| 4 | 6.63 | 0.278 | 1.544 / 55.9 | element 2, asphere |
| 5 | 49.712 | 0.056 | air | asphere |
| 6 | 2.444 | 0.416 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.363 | 0.16 | air | asphere |
| 8 | 7.569 | 0.563 | 1.544 / 55.9 | element 4, asphere |
| 9 | -3.8 | 0.123 | air | asphere |
| 10 | -2.969 | 0.528 | 1.639 / 23.5 | element 5, asphere |
| 11 | 82.403 | 0.231 | air | asphere |
| 12 | 9.51 | 1.25 | 1.53 / 55.8 | element 6, asphere |
| 13 | -1.815 | 0.591 | air | asphere |
| 14 | -7.522 | 0.6 | 1.514 / 56.8 | element 7, asphere |
| 15 | 1.898 | 0.84 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.166 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.0939 | -2.0747E-02 | 2.094E-02 | -9.3997E-03 | -1.2853E-02 | 1.605E-02 | -5.5323E-03 |
| 3 | -20.905 | -1.0411E-01 | 4.2868E-02 | -1.1417E-02 | -3.2821E-03 | 1.6226E-02 | -8.0878E-03 |
| 4 | 0 | -1.4083E-01 | 9.7817E-02 | -3.8791E-02 | 5.175E-03 | 1.068E-02 | -5.4479E-03 |
| 5 | -1 | -1.4779E-02 | 2.6894E-02 | -2.7733E-02 | 9.4238E-03 | -2.3576E-03 | 5.2035E-04 |
| 6 | -3.2092 | -2.0131E-02 | -1.6975E-02 | -2.6216E-03 | -2.8438E-03 | 0 | 0 |
| 7 | -1.9526 | -5.4365E-02 | 5.4301E-03 | -1.0637E-02 | -3.5097E-04 | 0 | 0 |
| 8 | -20 | -2.3983E-02 | -5.4118E-03 | 1.3182E-03 | -1.9507E-03 | -9.7462E-04 | 6.4967E-04 |
| 9 | -20 | 1.4025E-02 | -4.8831E-02 | 7.8545E-03 | 9.6945E-04 | 7.6967E-05 | 2.1061E-04 |
| 10 | -0.48158 | 9.6309E-02 | -1.1749E-01 | 6.8594E-02 | -2.7529E-02 | 8.2703E-03 | -1.0879E-03 |
| 11 | -1 | 1.0726E-02 | -3.1344E-02 | 2.1783E-02 | -7.2931E-03 | 1.6429E-03 | -1.8773E-04 |
| 12 | 5.7184 | -3.9919E-02 | 1.3514E-02 | -6.3259E-03 | 1.1799E-03 | 8.7374E-05 | -3.5512E-05 |
| 13 | -3.6113 | -2.0581E-02 | -3.9567E-03 | 6.5876E-03 | -2.4765E-03 | 3.523E-04 | -8.3722E-06 |
| 14 | -1.1322 | -4.2234E-02 | -1.5286E-02 | 1.5168E-02 | -4.7729E-03 | 6.7202E-04 | -3.4864E-05 |
| 15 | -4.1978 | -4.154E-02 | 8.4931E-03 | -9.7493E-04 | 4.2854E-05 | 3.8335E-07 | -5.8223E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 38.87 | mm | 0.311 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.03 | mm | 0.112 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 162.13 | mm | 1.3 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.73 | mm | 0.0378 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.47 | mm | 0.0358 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.89 | mm | 0.0231 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
