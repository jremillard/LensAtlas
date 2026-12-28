# Miniature camera lens, 6 elements, 3.73 mm, f/2.5

- lens: US9442274B2/embodiment-4
- source: US9442274B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.5
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.73 mm at f/2.5, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.173 | 0.495 | 1.544 / 55.9 | element 1, asphere |
| 2 | -11.656 | 0.05 | air | asphere |
| 3 | infinity | 0.035 | air | stop |
| 4 | 4.346 | 0.222 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.07 | 0.576 | air | asphere |
| 6 | 7.057 | 0.278 | 1.535 / 55.7 | element 3, asphere |
| 7 | -7.992 | 0.246 | air | asphere |
| 8 | -1.314 | 0.553 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.394 | 0.05 | air | asphere |
| 10 | -6.271 | 0.3 | 1.64 / 23.3 | element 5, asphere |
| 11 | -42.855 | 0.05 | air | asphere |
| 12 | 1.384 | 0.8 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.217 | 0.65 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 |  |
| 15 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.83854 | -2.7496E-02 | 1.8035E-02 | -8.0335E-02 | 8.4004E-02 | -3.8137E-02 | -1.0419E-02 | 0 |
| 2 | -1 | -2.6592E-02 | 3.4658E-02 | 3.4861E-02 | -1.7403E-01 | 1.2058E-01 | -2.5771E-02 | 0 |
| 4 | -1 | -1.4564E-01 | 1.6383E-01 | 4.2113E-02 | -3.3342E-01 | 9.7893E-02 | 1.4709E-01 | 0 |
| 5 | -7.2625 | -6.3053E-02 | 6.1477E-02 | 5.8733E-02 | -2.8742E-01 | 2.1354E-01 | -4.4335E-02 | 0 |
| 6 | -1 | -6.1842E-02 | -1.4243E-01 | 3.1828E-01 | -6.3138E-01 | 4.8326E-01 | -1.2712E-01 | -4.0525E-03 |
| 7 | 1 | 3.3848E-02 | -1.2644E-01 | 2.0405E-01 | -3.1757E-01 | 2.1968E-01 | -5.7655E-02 | 5.959E-03 |
| 8 | -7.1825 | -5.1222E-02 | 1.1548E-01 | -4.1068E-02 | 5.4138E-03 | -1.3292E-03 | 3.6294E-04 | 0 |
| 9 | -1.3152 | -2.6091E-02 | 1.1389E-01 | -1.5078E-01 | 1.3206E-01 | -5.7825E-02 | 1.1912E-02 | -9.2747E-04 |
| 10 | -6.7946 | 1.6377E-02 | -2.3407E-02 | 7.8411E-03 | -1.6847E-03 | 2.4198E-04 | -3.2088E-05 | 0 |
| 11 | 1.8346 | -5.7419E-03 | -1.556E-02 | 9.6034E-03 | -2.8419E-03 | 5.7324E-04 | -8.2785E-05 | 5.4573E-06 |
| 12 | -8.0475 | -5.278E-02 | -1.5023E-02 | 1.1862E-02 | -2.5296E-03 | 2.4069E-04 | -9.0567E-06 | 3.0349E-08 |
| 13 | -3.9969 | -4.9931E-02 | 7.8565E-03 | -6.5452E-04 | -9.7548E-05 | 2.8898E-05 | -3.0975E-06 | 1.4944E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.41 | mm | 0.0273 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.5 | mm | 0.052 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.05 | mm | 0.0564 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 29.23 | mm | 0.234 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.52 | mm | 0.0922 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 26.77 | mm | 0.214 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- The blank cells of the A16 rows are lost in the patent text; which surfaces carry the values (6,
  7, 9, 11, 12, 13) was found from the sharpness of the image.
