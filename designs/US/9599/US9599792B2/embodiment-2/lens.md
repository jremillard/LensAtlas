# Miniature camera lens, 6 elements, 4.576 mm, f/1.6

- lens: US9599792B2/embodiment-2
- source: US9599792B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.576
- f_number: 1.6
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.576 mm at
f/1.6, with a half field of 40 degrees.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3154 | air | stop |
| 2 | 4.0076 | 0.6718 | 1.565 / 58 | element 1, asphere |
| 3 | -18.8754 | 0.6007 | air | asphere |
| 4 | -11.2226 | 0.4307 | 1.565 / 58 | element 2, asphere |
| 5 | -4.8378 | 0.1827 | air | asphere |
| 6 | -5.8904 | 0.5415 | 1.565 / 58 | element 3, asphere |
| 7 | -3.4074 | 0.1842 | air | asphere |
| 8 | -1.54 | 0.7749 | 1.65 / 21.4 | element 4, asphere |
| 9 | -3.3776 | 0.1633 | air | asphere |
| 10 | 3.016 | 1.1819 | 1.565 / 54.5 | element 5, asphere |
| 11 | -4.4246 | 0.5194 | air | asphere |
| 12 | -6.9055 | 0.4359 | 1.514 / 56.8 | element 6, asphere |
| 13 | 2.2517 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4626 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.205377 | -7.59726E-03 | -8.16139E-03 | 1.75949E-03 | -1.81027E-03 | 0 | 0 |
| 3 | 49.999317 | -1.75989E-02 | -7.73962E-03 | -1.93227E-04 | -3.02134E-04 | 0 | 0 |
| 4 | 49.760527 | -2.63592E-03 | -9.40957E-03 | -2.41494E-03 | 1.27018E-03 | 0 | 0 |
| 5 | 7.11997 | 2.78392E-02 | -2.18658E-02 | -1.10958E-03 | 1.33444E-03 | 0 | 0 |
| 6 | 1.22896 | 6.66862E-03 | -1.4755E-02 | 5.0814E-04 | -1.97833E-04 | 0 | 0 |
| 7 | 0.455917 | -3.48702E-02 | 8.9964E-03 | -2.23088E-03 | -1.69705E-04 | 0 | 0 |
| 8 | -0.497205 | 4.92595E-02 | -4.4699E-03 | 7.96647E-04 | 2.54373E-04 | 0 | 0 |
| 9 | -0.607712 | 2.29633E-03 | 1.78339E-03 | 2.7902E-05 | 5.72852E-05 | 0 | 0 |
| 10 | -5.968629 | -5.73944E-03 | 7.7962E-04 | -1.23381E-04 | -1.65884E-05 | -1.82854E-07 | -2.66849E-08 |
| 11 | -41.523474 | 1.28628E-02 | -1.10319E-03 | -9.63076E-05 | -3.16021E-06 | 2.68034E-07 | 8.36253E-08 |
| 12 | 1.32977 | -1.08984E-02 | 7.08241E-04 | 5.71131E-05 | 2.06375E-06 | -1.17827E-07 | -3.44014E-08 |
| 13 | -8.098738 | -6.00694E-03 | -1.13742E-04 | 2.02838E-05 | 4.03104E-07 | -1.16751E-08 | -6.5555E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5758 | mm | 0.0183 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.9135 | mm | 0.0473 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.6925 | mm | 0.118 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.2625 | mm | 0.106 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.2223 | mm | 0.0418 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.3674 | mm | 0.0269 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.251 | mm | 0.026 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 9, 10, 11,
  12 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
