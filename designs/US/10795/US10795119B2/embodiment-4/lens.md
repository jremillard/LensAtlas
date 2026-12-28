# Wide-angle lens, 6 elements, 2.19 mm, f/2.45

- lens: US10795119B2/embodiment-4
- source: US10795119B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.19
- f_number: 2.45
- half_field_deg: 62.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.19 mm at f/2.45, with a half field of 62.3 degrees.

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
- Half field: 62.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.404 | 0.3 | 1.515 / 56.8 | element 1, asphere |
| 2 | 2.282 | 0.46 | air | asphere |
| 3 | infinity | 0.022 | air | stop |
| 4 | 7.528 | 0.802 | 1.55 / 50.9 | element 2, asphere |
| 5 | -1.064 | 0.03 | air | asphere |
| 6 | 3.698 | 0.24 | 1.666 / 20.3 | element 3, asphere |
| 7 | 1.639 | 0.202 | air | asphere |
| 8 | 31.642 | 0.474 | 1.515 / 56.8 | element 4, asphere |
| 9 | 2.21 | 0.08 | air | asphere |
| 10 | 2.248 | 0.821 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.859 | 0.135 | air | asphere |
| 12 | 1.816 | 0.624 | 1.61 / 27 | element 6, asphere |
| 13 | 0.859 | 0.6 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.142 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 90 | 2.8857E-01 | -2.5156E-01 | 2.5589E-01 | -1.6707E-01 | 5.9598E-02 | -1.4365E-02 | 0 |
| 2 | -11.048 | 6.4135E-01 | -4.4667E-01 | 1.1619E+00 | -1.0596E+00 | 1.6549E+00 | -1.2356E+00 | 0 |
| 4 | 0 | -5.8262E-02 | -2.8345E-01 | 7.3691E-01 | -2.6381E+00 | 0 | 0 | 0 |
| 5 | 0.051716 | 7.5595E-02 | -1.5815E-01 | 2.0673E-01 | -1.2762E+00 | 2.783E+00 | -2.42E+00 | 0 |
| 6 | 6.8361 | -2.6024E-01 | 3.2666E-01 | -6.8092E-01 | 7.0127E-01 | -3.5681E-01 | 6.1712E-02 | 0 |
| 7 | -0.19435 | -3.1534E-01 | 4.4222E-01 | -5.7649E-01 | 4.6026E-01 | -1.9944E-01 | 0 | 0 |
| 8 | -89.596 | -1.6459E-02 | -3.3139E-04 | 1.6228E-01 | -2.282E-01 | 1.3345E-01 | -3.01E-02 | 0 |
| 9 | -25.439 | -2.3271E-01 | 5.0367E-01 | -1.2534E+00 | 1.7733E+00 | -1.4411E+00 | 6.1329E-01 | -1.0364E-01 |
| 10 | -7.2794 | -2.0697E-01 | 3.6749E-01 | -6.2432E-01 | 6.0871E-01 | -3.154E-01 | 6.3228E-02 | 0 |
| 11 | -0.062218 | -3.2904E-01 | 7.3571E-01 | -9.6767E-01 | 8.4053E-01 | -4.3468E-01 | 1.1858E-01 | -1.2969E-02 |
| 12 | -32.141 | -3.4369E-01 | -1.1615E-01 | 4.4359E-01 | -4.0582E-01 | 1.7932E-01 | -3.7793E-02 | 3.0227E-03 |
| 13 | -3.7701 | -2.0896E-01 | 1.3585E-01 | -5.6926E-02 | 1.4656E-02 | -2.2576E-03 | 1.8848E-04 | -6.4662E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.19 | mm | 0.00876 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.6 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.75 | mm | 0.014 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.64 | mm | 0.0371 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.64 | mm | 0.0371 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.01 | mm | 0.0161 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.55 | mm | 0.0284 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
