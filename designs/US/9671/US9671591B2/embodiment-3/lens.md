# Miniature camera lens, 7 elements, 4.64 mm, f/2

- lens: US9671591B2/embodiment-3
- source: US9671591B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.64
- f_number: 2
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 4.64 mm at f/2, with a half field of 41 degrees.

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
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.183 | air | stop |
| 2 | 2.968 | 0.434 | 1.514 / 56.8 | element 1, asphere |
| 3 | 3.023 | 0.076 | air | asphere |
| 4 | 7.126 | 0.275 | 1.544 / 55.9 | element 2, asphere |
| 5 | 67.767 | 0.05 | air | asphere |
| 6 | 2.287 | 0.442 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.209 | 0.166 | air | asphere |
| 8 | 6.388 | 0.565 | 1.544 / 55.9 | element 4, asphere |
| 9 | -3.03 | 0.05 | air | asphere |
| 10 | -4.074 | 0.476 | 1.639 / 23.5 | element 5, asphere |
| 11 | 9.481 | 0.334 | air | asphere |
| 12 | -34.556 | 1.234 | 1.53 / 55.8 | element 6, asphere |
| 13 | -1.553 | 0.562 | air | asphere |
| 14 | -25.506 | 0.6 | 1.514 / 56.8 | element 7, asphere |
| 15 | 1.484 | 0.84 | air | asphere |
| 16 | infinity | 0.3 | 1.519 / 64.2 |  |
| 17 | infinity | 0.197 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.9875 | -2.1311E-02 | 3.0511E-02 | -2.0597E-02 | -8.7742E-03 | 1.605E-02 | -5.5323E-03 |
| 3 | -18.419 | -1.0748E-01 | 4.6144E-02 | -1.3045E-02 | -2.7408E-03 | 1.6226E-02 | -8.0878E-03 |
| 4 | 0 | -1.3486E-01 | 9.76E-02 | -3.3164E-02 | 2.2853E-03 | 1.068E-02 | -5.4479E-03 |
| 5 | -1 | -6.9456E-03 | 2.5899E-02 | -2.4166E-02 | 8.1611E-03 | -2.3576E-03 | 5.2035E-04 |
| 6 | -3.2732 | -1.9888E-02 | -1.6587E-02 | -3.8105E-03 | -1.341E-04 | 0 | 0 |
| 7 | -1.4055 | -5.0154E-02 | 7.4581E-03 | -1.0094E-02 | -6.9773E-04 | 0 | 0 |
| 8 | 2.9726 | -1.8421E-02 | 8.4578E-04 | -1.662E-03 | -3.3565E-03 | -1.1178E-03 | 7.5884E-04 |
| 9 | -20 | 3.0852E-02 | -5.4531E-02 | 7.1141E-03 | 1.0817E-03 | 1.8454E-04 | 1.6806E-04 |
| 10 | 0.98256 | 8.6396E-02 | -1.1576E-01 | 6.9426E-02 | -2.7804E-02 | 8.0448E-03 | -1.022E-03 |
| 11 | -1 | -7.4135E-03 | -2.6931E-02 | 2.1329E-02 | -7.4233E-03 | 1.6331E-03 | -1.7639E-04 |
| 12 | 3 | 2.3096E-02 | -3.9596E-02 | 2.4146E-02 | -1.2448E-02 | 3.6069E-03 | -3.779E-04 |
| 13 | -4.0027 | -1.5001E-02 | -7.0085E-03 | 5.9306E-03 | -2.5159E-03 | 3.7442E-04 | 1.8537E-06 |
| 14 | -1.1322 | -4.9004E-02 | 2.6225E-03 | -8.0242E-04 | 6.3336E-04 | -1.5799E-04 | 1.3257E-05 |
| 15 | -5.7862 | -2.5015E-02 | 3.1451E-03 | -1.9846E-04 | -1.2509E-05 | 1.9163E-06 | -5.8223E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.64 | mm | 0.0186 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 85.93 | mm | 0.687 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.55 | mm | 0.116 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 117.88 | mm | 0.943 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.84 | mm | 0.0307 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.36 | mm | 0.0349 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated 119.473): nearly powerless element; printed 117.88 vs
  119.47 from the table.
- **Doubtful value** `f_element5` (calculated -4.39916): printed -4.36 is 0.9% off the printed radii
  and index (-4.399).
