# Wide-angle lens, 6 elements, 2.74 mm, f/1.86

- lens: US10656386B2/embodiment-4
- source: US10656386B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.74
- f_number: 1.86
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 2.74 mm at f/1.86, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.272 | 0.273 | 1.545 / 56 | element 1, asphere |
| 2 | -8.271 | -0.065 | air | asphere |
| 3 | infinity | 0.185 | air | stop |
| 4 | -3.926 | 0.497 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.814 | -0.234 | air | asphere |
| 6 | infinity | 0.264 | air |  |
| 7 | 1.686 | 0.24 | 1.66 / 20.4 | element 3, asphere |
| 8 | 1.426 | 0.472 | air | asphere |
| 9 | -1.107 | 0.281 | 1.639 / 23.5 | element 4, asphere |
| 10 | -2.176 | 0.03 | air | asphere |
| 11 | 11.003 | 0.756 | 1.544 / 55.9 | element 5, asphere |
| 12 | -0.616 | 0.03 | air | asphere |
| 13 | 5.635 | 0.352 | 1.544 / 55.9 | element 6, asphere |
| 14 | 0.6 | 0.8 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 13.035 | -1.6299E-01 | -1.8868E-01 | 2.6922E-01 | -7.2246E-01 | 8.8593E-01 | -3.0794E-01 | 0 |
| 2 | 12.036 | -9.0345E-02 | -2.3245E-01 | 1.0117E-01 | 1.8073E-01 | -1.6088E-01 | 9.6032E-02 | 0 |
| 4 | -1.5203 | 1.7314E-01 | -5.1565E-01 | 9.4592E-01 | -2.3226E+00 | 4.065E+00 | -3.9842E+00 | 1.3023E+00 |
| 5 | 1.1437 | -2.2677E-02 | -1.533E-01 | 2.8626E-02 | 7.6622E-01 | -2.3342E+00 | 2.7021E+00 | -1.1989E+00 |
| 7 | -20.327 | 2.0222E-01 | -1.5626E+00 | 3.231E+00 | -4.7485E+00 | 4.0731E+00 | -1.5538E+00 | 1.3436E-01 |
| 8 | -3.9507 | 1.2662E-02 | -5.0898E-01 | 9.4591E-01 | -1.0321E+00 | 7.3033E-01 | -3.098E-01 | 5.4519E-02 |
| 9 | -5.837 | 4.8853E-02 | -5.106E-01 | 1.1856E+00 | -9.2961E-01 | 2.0304E-01 | 7.6361E-02 | -3.1804E-02 |
| 10 | -67.441 | -2.8019E-01 | 7.0754E-01 | -1.5437E+00 | 1.8989E+00 | -1.3575E+00 | 5.4144E-01 | -9.0199E-02 |
| 11 | 13.509 | -2.1861E-01 | 4.992E-01 | -6.1811E-01 | 4.7291E-01 | -2.1782E-01 | 5.3899E-02 | -5.5165E-03 |
| 12 | -3.6971 | -1.0833E-01 | -8.1761E-03 | 2.8129E-01 | -2.4877E-01 | 9.3772E-02 | -1.6931E-02 | 1.2022E-03 |
| 13 | -6.963 | -3.9857E-02 | -3.4151E-02 | 2.2E-02 | -6.5279E-03 | 1.3288E-03 | -1.6635E-04 | 8.8899E-06 |
| 14 | -5.3743 | -5.6991E-02 | 1.1169E-02 | -8.7704E-04 | -4.5389E-04 | 1.765E-04 | -2.6313E-05 | 1.4313E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.74 | mm | 0.011 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.95 | mm | 0.0476 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.73 | mm | 0.0458 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -22.09 | mm | 0.177 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.93 | mm | 0.0314 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.27 | mm | 0.0102 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
