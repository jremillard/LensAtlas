# Miniature camera lens, 7 elements, 4.77 mm, f/2.15

- lens: US9671591B2/embodiment-6
- source: US9671591B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.77
- f_number: 2.15
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 4.77 mm at f/2.15, with a half field of 40.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.607 | 0.456 | 1.544 / 55.9 | element 1, asphere |
| 2 | 9.345 | 0 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 6.831 | 0.3 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.871 | 0.229 | air | asphere |
| 6 | 2.637 | 0.3 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.842 | 0.339 | air | asphere |
| 8 | -74.312 | 0.666 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.768 | 0.084 | air | asphere |
| 10 | 23.953 | 0.3 | 1.608 / 25.7 | element 5, asphere |
| 11 | 3.962 | 0.488 | air | asphere |
| 12 | -20.599 | 0.855 | 1.544 / 55.9 | element 6, asphere |
| 13 | -1.732 | 0.365 | air | asphere |
| 14 | -17.811 | 0.628 | 1.53 / 55.8 | element 7, asphere |
| 15 | 1.485 | 0.6 | air | asphere |
| 16 | infinity | 0.175 | 1.519 / 64.2 |  |
| 17 | infinity | 0.471 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.55297 | -7.6032E-03 | 7.4994E-03 | -1.0763E-02 | -5.9447E-03 | 1.1968E-02 | -5.5323E-03 |
| 2 | -10.144 | -9.6166E-02 | 7.4991E-02 | -2.949E-02 | -1.6013E-02 | 2.1483E-02 | -8.0878E-03 |
| 4 | 0 | -8.9886E-02 | 8.7448E-02 | -3.9773E-02 | -2.4637E-03 | 1.3457E-02 | -5.4479E-03 |
| 5 | -1 | -3.3265E-02 | 3.4062E-02 | -2.5969E-02 | 1.1977E-02 | -3.1647E-03 | -3.6061E-06 |
| 6 | -8.2814 | -1.9225E-02 | -1.1578E-02 | -1.0501E-02 | 1.0671E-03 | 0 | 0 |
| 7 | -0.9428 | -4.6633E-02 | -2.4536E-03 | -7.0138E-03 | 5.4507E-04 | 0 | 0 |
| 8 | 3 | -1.8572E-02 | 1.1814E-02 | -2.4444E-02 | 1.5649E-02 | -4.3388E-03 | 3.9678E-04 |
| 9 | -12.675 | 2.4901E-02 | -5.8431E-02 | 1.2593E-02 | 1.5606E-03 | -3.3702E-04 | -5.3848E-05 |
| 10 | -1 | 8.0628E-02 | -1.1321E-01 | 6.6286E-02 | -2.8482E-02 | 8.0051E-03 | -1.0142E-03 |
| 11 | -1 | -1.4278E-03 | -3.4217E-02 | 2.0461E-02 | -7.474E-03 | 1.6525E-03 | -1.5861E-04 |
| 12 | 3 | 5.7584E-02 | -3.2215E-02 | 2.7724E-04 | 3.6952E-03 | -1.2301E-03 | 1.2432E-04 |
| 13 | -5.9448 | 3.0406E-02 | -5.0596E-03 | -1.1199E-02 | 5.4952E-03 | -1.0511E-03 | 7.6673E-05 |
| 14 | -1.1322 | -1.846E-02 | -2.2846E-02 | 6.8102E-03 | -4.4162E-04 | -3.3555E-05 | 3.6617E-06 |
| 15 | -5.8392 | -2.9727E-02 | 3.6302E-03 | -2.4555E-04 | -4.8613E-06 | 1.3839E-06 | -4.4656E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.77 | mm | 0.0191 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.46 | mm | 0.0517 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.41 | mm | 0.115 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 44.04 | mm | 0.352 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.24 | mm | 0.0419 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.78 | mm | 0.0622 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.41 | mm | 0.0273 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.55 | mm | 0.0204 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -14.5554): printed -14.41 is 1% off the printed radii
  and index (-14.555).
- **Doubtful value** `f_element5` (calculated -7.85249): printed -7.78 is 0.9% off the printed radii
  and index (-7.852).
