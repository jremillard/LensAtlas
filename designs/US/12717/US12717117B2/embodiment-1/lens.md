# Miniature camera lens, 6 elements, 3.26 mm, f/2.41

- lens: US12717117B2/embodiment-1
- source: US12717117B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.26
- f_number: 2.41
- half_field_deg: 42.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.26 mm at f/2.41, with a half field of 42.9 degrees.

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
- Half field: 42.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.3333 | 0.2 | 1.545 / 56.1 | element 1, asphere |
| 2 | 1.5961 | 0.782 | air | asphere |
| 3 | infinity | 0.089 | air | stop |
| 4 | 111.6549 | 0.508 | 1.534 / 55.9 | element 2, asphere |
| 5 | -2.0307 | 0.1 | air | asphere |
| 6 | infinity | 4.2 | 1.829 / 34.9 |  |
| 7 | infinity | 0.5 | air |  |
| 8 | 6.1271 | 0.22 | 1.686 / 18.4 | element 3, asphere |
| 9 | 2.4433 | 0.085 | air | asphere |
| 10 | 3.8026 | 1.63 | 1.544 / 56 | element 4, asphere |
| 11 | -5.8928 | 0.1 | air | asphere |
| 12 | infinity | 0.992 | air |  |
| 13 | 5.1119 | 1.74 | 1.544 / 56 | element 5, asphere |
| 14 | -3.2476 | 0.16 | air | asphere |
| 15 | 1.6125 | 0.43 | 1.686 / 18.4 | element 6, asphere |
| 16 | 1.0339 | 0.957 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.154 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -30.8916 | 2.8888215E-02 | -7.6055978E-02 | 2.4831432E-02 | 3.4675841E-02 | -5.1473829E-02 | 2.7060015E-02 | -5.1791716E-03 |
| 2 | -4.17687 | 1.7521274E-01 | -6.3268869E-02 | -2.5353143E-01 | 7.3727805E-01 | -9.3789552E-01 | 5.9258094E-01 | -1.4563788E-01 |
| 4 | -0.000000003 | 1.8432775E-02 | -6.0825284E-02 | 3.16157E-01 | -9.5193264E-01 | 1.6461067E+00 | -1.6269729E+00 | 8.5038304E-01 |
| 5 | -0.286568 | -6.927458E-03 | -1.0484617E-02 | 3.2731199E-02 | -8.4255791E-02 | 9.8269293E-02 | -5.3933931E-02 | 1.0193941E-02 |
| 8 | -90 | -3.5689437E-02 | 4.5556723E-02 | -1.9597207E-02 | -9.325286E-03 | 1.728761E-02 | -1.1290649E-02 | 4.386098E-03 |
| 9 | -8.8143 | -4.0575567E-02 | 5.9574699E-02 | -4.382574E-02 | 2.1495131E-02 | -7.6419026E-03 | 1.9768804E-03 | -3.5912668E-04 |
| 10 | -12.6633 | 2.4299197E-02 | -3.3241909E-02 | 2.5913032E-02 | -1.2446136E-02 | 4.1420307E-03 | -9.9845953E-04 | 1.712996E-04 |
| 11 | 1.63424 | 3.6611443E-02 | -3.164487E-02 | 9.8392224E-03 | -4.5608043E-04 | -7.5398157E-04 | 3.0665784E-04 | -5.8048527E-05 |
| 13 | -39.7198 | 8.2646976E-02 | -4.6391842E-02 | 1.8762565E-02 | -6.0506708E-03 | 1.3770157E-03 | -2.020512E-04 | 1.8074887E-05 |
| 14 | -3.99133 | 6.2900325E-02 | -2.3784716E-02 | 1.2651265E-03 | 1.5206918E-03 | -6.1488488E-04 | 1.3409785E-04 | -1.8486825E-05 |
| 15 | -1.79805 | -5.6190602E-02 | -6.6641189E-03 | -1.0731058E-02 | 1.0858548E-02 | -3.8862549E-03 | 7.602016E-04 | -8.9827069E-05 |
| 16 | -1.62115 | -6.127672E-02 | -2.4529522E-02 | 1.694938E-02 | -4.1857323E-03 | 5.6353063E-04 | -4.4132811E-05 | 1.8963953E-06 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 |
| 4 | -1.8219217E-01 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 8 | -1.086508E-03 | 1.68238E-04 | -1.4846622E-05 | 5.6976026E-07 |
| 9 | 4.2965167E-05 | -3.0209908E-06 | 9.4104638E-08 | 0 |
| 10 | -1.9591461E-05 | 1.3237226E-06 | -3.9695655E-08 | 0 |
| 11 | 5.5803428E-06 | -2.1639684E-07 | 0 | 0 |
| 13 | -8.9854381E-07 | 1.9055426E-08 | 0 | 0 |
| 14 | 1.558495E-06 | -7.2328088E-08 | 1.4060425E-09 | 0 |
| 15 | 6.4319516E-06 | -2.5783913E-07 | 4.4463263E-09 | 0 |
| 16 | -3.4552925E-08 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.26 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.66 | mm | 0.0293 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.74 | mm | 0.0299 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.07 | mm | 0.0486 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.52 | mm | 0.0362 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.94 | mm | 0.0315 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.02 | mm | 0.0482 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
