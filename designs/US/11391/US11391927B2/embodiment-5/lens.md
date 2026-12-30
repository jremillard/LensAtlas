# Miniature camera lens, 7 elements, 4.77 mm, f/2.08

- lens: US11391927B2/embodiment-5
- source: US11391927B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.77
- f_number: 2.08
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 4.77 mm at f/2.08, with a half field of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 2.64 | 0.567 | 1.544 / 55.9 | element 1, asphere |
| 3 | 15.733 | 0.058 | air | asphere |
| 4 | 46.28 | 0.27 | 1.608 / 25.7 | element 2, asphere |
| 5 | 8.093 | 0.183 | air | asphere |
| 6 | 2.446 | 0.186 | 1.608 / 25.7 | element 3, asphere |
| 7 | 2.271 | 0.29 | air | asphere |
| 8 | 19.686 | 0.66 | 1.544 / 55.9 | element 4, asphere |
| 9 | -3.345 | 0.053 | air | asphere |
| 10 | -13.94 | 0.3 | 1.608 / 25.7 | element 5, asphere |
| 11 | 6.673 | 0.492 | air | asphere |
| 12 | -40.234 | 0.946 | 1.544 / 55.9 | element 6, asphere |
| 13 | -1.745 | 0.451 | air | asphere |
| 14 | -10.057 | 0.6 | 1.514 / 56.8 | element 7, asphere |
| 15 | 1.55 | 0.6 | air | asphere |
| 16 | infinity | 0.175 | 1.517 / 64.2 |  |
| 17 | infinity | 0.472 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.43271 | -6.736E-03 | 1.1231E-02 | -1.2117E-02 | -4.3429E-03 | 1.3167E-02 | -5.5323E-03 |
| 3 | -10.144 | -9.6166E-02 | 7.9768E-02 | -1.6616E-02 | -1.5309E-02 | 1.6502E-02 | -8.0878E-03 |
| 4 | 0 | -8.9886E-02 | 1.0015E-01 | -3.557E-02 | -4.28E-03 | 8.5799E-03 | -5.4479E-03 |
| 5 | -1 | -2.5711E-02 | 2.8035E-02 | -2.2133E-02 | 5.5664E-03 | -3.1647E-03 | 5.8623E-04 |
| 6 | -6.8347 | -3.1996E-02 | -2.0165E-02 | -6.6237E-03 | -1.1782E-03 | 0 | 0 |
| 7 | -2.2884 | -5.5759E-02 | 1.6019E-03 | -8.9913E-03 | 1.7552E-03 | 0 | 0 |
| 8 | -19.782 | -2.5055E-02 | 1.1191E-03 | -1.0895E-03 | -2.4391E-04 | 1.9517E-04 | 4.3996E-05 |
| 9 | -20 | 2.4901E-02 | -5.6742E-02 | 1.0915E-02 | 1.4093E-03 | -1.5342E-04 | -7.6618E-06 |
| 10 | -12.279 | 8.7468E-02 | -1.1241E-01 | 6.7537E-02 | -2.8202E-02 | 7.9735E-03 | -1.0523E-03 |
| 11 | -1 | -1.4278E-03 | -3.0796E-02 | 2.0747E-02 | -7.4854E-03 | 1.6382E-03 | -1.614E-04 |
| 12 | -7.4621 | 3.6249E-02 | -2.1733E-02 | -3.3241E-04 | 1.2865E-03 | -2.8909E-04 | 1.9534E-05 |
| 13 | -6.1424 | -8.3522E-04 | 1.1932E-02 | -1.1756E-02 | 3.3281E-03 | -4.1769E-04 | 2.3168E-05 |
| 14 | -1.1322 | -2.8848E-02 | -1.3697E-02 | 5.3934E-03 | -9.0001E-04 | 1.0536E-04 | -5.9314E-06 |
| 15 | -6.056 | -2.9529E-02 | 4.1553E-03 | -3.9542E-04 | 1.6252E-05 | -2.1557E-07 | 2.4365E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.77 | mm | 0.0191 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.74 | mm | 0.0459 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.18 | mm | 0.129 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -87.48 | mm | 0.7 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.31 | mm | 0.0425 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.38 | mm | 0.059 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.32 | mm | 0.0266 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.57 | mm | 0.0206 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Corrected on 2026-12-30: the aspheric term A14 of surface 9 is -7.6618E-06; the patent prints
  4.6618E-06. US9671591B2 prints the same lens with -7.6618E-06. With both corrections of this lens
  the light spots from the middle to the edge of the field are 1.3, 3.2, 3.3, 6.3 micrometers; with
  the printed values 1.3, 2.5, 10, 110.
- Corrected on 2026-12-30: the aspheric term A10 of surface 15 is 1.6252E-05; the patent prints
  1.6252E-06. US9671591B2 prints the same lens with 1.6252E-05. With both corrections of this lens
  the light spots from the middle to the edge of the field are 1.3, 3.2, 3.3, 6.3 micrometers; with
  the printed values 1.3, 2.5, 10, 110.
