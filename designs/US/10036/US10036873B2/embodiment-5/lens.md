# Wide-angle lens, 6 elements, 2.63 mm, f/1.89

- lens: US10036873B2/embodiment-5
- source: US10036873B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.63
- f_number: 1.89
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.63 mm at f/1.89, with a half field of 47.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 0.29 | 1.544 / 55.9 | element 1, asphere |
| 2 | -9.616 | 0.03 | air | asphere |
| 3 | 1.529 | 0.3 | 1.544 / 55.9 | element 2, asphere |
| 4 | 2.044 | 0.085 | air | asphere |
| 5 | infinity | 0.143 | air | stop |
| 6 | -50 | 0.407 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.943 | 0.03 | air | asphere |
| 8 | -18.947 | 0.27 | 1.66 / 20.4 | element 4, asphere |
| 9 | 6.399 | 0.356 | air | asphere |
| 10 | -1.628 | 0.743 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.688 | 0.124 | air | asphere |
| 12 | 4.391 | 0.509 | 1.547 / 40.9 | element 6, asphere |
| 13 | 0.767 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.215 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 90 | 6.1008E-02 | -6.5987E-02 | 4.064E-02 | -9.1123E-03 | 0 | 0 | 0 |
| 2 | -90 | 1.1694E-02 | -1.5979E-02 | 2.4028E-02 | -5.8061E-03 | 0 | 0 | 0 |
| 3 | -1.4328 | -1.3207E-01 | 3.435E-02 | -2.2226E-01 | 1.7213E-01 | 0 | 0 | 0 |
| 4 | -25.682 | 1.6593E-01 | -8.1817E-01 | 7.179E-01 | 0 | 0 | 0 | 0 |
| 6 | -13.651 | -9.9837E-03 | -3.2052E-01 | 4.4651E-01 | -7.1234E-01 | 0 | 0 | 0 |
| 7 | -0.55478 | -2.6561E-01 | 2.28E-01 | -5.9142E-01 | 3.5443E-01 | -3.6054E-01 | 0 | 0 |
| 8 | -6.6605 | -5.1132E-01 | 5.7324E-01 | -2.6864E+00 | 7.5971E+00 | -1.2976E+01 | 9.2304E+00 | 0 |
| 9 | -24.486 | -2.1475E-01 | 1.3636E-02 | -1.3521E-01 | 5.9454E-01 | -1.1156E+00 | 7.2944E-01 | 0 |
| 10 | 0.18462 | -8.329E-02 | 8.0594E-01 | -3.667E+00 | 8.428E+00 | -1.04E+01 | 6.565E+00 | -1.6342E+00 |
| 11 | -2.4086 | -4.208E-02 | -4.2246E-01 | 1.0811E+00 | -1.6756E+00 | 1.5266E+00 | -6.8905E-01 | 1.1922E-01 |
| 12 | 1.561 | -8.3568E-02 | -9.3775E-02 | 1.1473E-01 | -5.8565E-02 | 1.532E-02 | -1.9121E-03 | 8.4922E-05 |
| 13 | -5.0714 | -7.0014E-02 | 1.8635E-02 | -2.2786E-03 | -4.5483E-04 | 1.7952E-04 | -2.3256E-05 | 1.1639E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.63 | mm | 0.0105 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 17.52 | mm | 0.14 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.26 | mm | 0.0741 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.71 | mm | 0.0297 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.22 | mm | 0.0578 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.72 | mm | 0.0138 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.79 | mm | 0.0143 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
