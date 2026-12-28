# Miniature camera lens, 6 elements, 4.35 mm, f/2.15

- lens: US10613297B2/embodiment-4
- source: US10613297B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.35
- f_number: 2.15
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.35 mm at f/2.15, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.287 | air | stop |
| 2 | 1.887 | 0.554 | 1.545 / 56.1 | element 1, asphere |
| 3 | 21.557 | 0.172 | air | asphere |
| 4 | -13.278 | 0.24 | 1.614 / 26 | element 2, asphere |
| 5 | 6.882 | 0.277 | air | asphere |
| 6 | 16.089 | 1.046 | 1.614 / 26 | element 3, asphere |
| 7 | 6.217 | 0.093 | air | asphere |
| 8 | 26.02 | 0.84 | 1.545 / 56.1 | element 4, asphere |
| 9 | -2.154 | 0.123 | air | asphere |
| 10 | 6.987 | 0.338 | 1.614 / 26 | element 5, asphere |
| 11 | 6.54 | 0.849 | air | asphere |
| 12 | -16.603 | 0.301 | 1.534 / 55.9 | element 6, asphere |
| 13 | 2.244 | 0.3 | air | asphere |
| 14 | infinity | 0.15 | 1.517 / 64.2 |  |
| 15 | infinity | 0.391 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.036385 | -4.4972E-04 | 6.4481E-03 | -1.1268E-02 | 1.7942E-02 | -8.3173E-03 | -3.8138E-03 | 0 |
| 3 | 85.254 | -5.1461E-02 | 2.1523E-02 | 1.1187E-01 | -2.0484E-01 | 1.2031E-01 | -2.7937E-02 | 0 |
| 4 | -90 | -1.6507E-01 | 3.7792E-01 | -4.143E-01 | 2.8357E-01 | -1.7166E-01 | 6.1227E-02 | 0 |
| 5 | -89.799 | -1.2968E-01 | 3.213E-01 | -2.9464E-01 | 8.654E-02 | -1.9852E-03 | -1.6155E-03 | -5.8102E-10 |
| 6 | 83.881 | -1.2421E-01 | 4.082E-02 | 1.1722E-02 | -6.1477E-02 | 1.2925E-02 | 7.528E-03 | -1.0773E-02 |
| 7 | -90 | 4.0849E-02 | -2.2797E-01 | 2.6462E-01 | -1.5365E-01 | 4.8302E-02 | -8.765E-03 | 8.7843E-04 |
| 8 | 2.6067 | 8.1922E-02 | -2.9889E-01 | 3.2746E-01 | -1.7105E-01 | 4.4042E-02 | -4.4836E-03 | 0 |
| 9 | -0.74555 | 2.2823E-03 | -6.5992E-02 | 1.0458E-01 | -7.8467E-02 | 3.1922E-02 | -6.3688E-03 | 4.8014E-04 |
| 10 | 11.02 | -1.2808E-01 | 7.5606E-02 | -2.2091E-02 | -9.1784E-03 | 5.173E-03 | -6.0917E-04 | 0 |
| 11 | 6.3982 | -9.5347E-02 | 9.7692E-02 | -6.473E-02 | 2.1771E-02 | -3.9419E-03 | 3.7723E-04 | -1.5332E-05 |
| 12 | -5.3252 | -1.4978E-01 | 7.0834E-02 | -2.395E-02 | 6.5024E-03 | -1.2056E-03 | 1.2546E-04 | -5.3651E-06 |
| 13 | -0.42329 | -1.3703E-01 | 4.9296E-02 | -1.5508E-02 | 3.2759E-03 | -4.2854E-04 | 3.096E-05 | -9.6448E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.76 | mm | 0.0301 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.35 | mm | 0.0588 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -17.2 | mm | 0.138 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.69 | mm | 0.0295 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -234.05 | mm | 1.87 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.68 | mm | 0.0294 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
