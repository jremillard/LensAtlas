# Miniature camera lens, 5 elements, 7.01 mm, f/2.82

- lens: US9864165B2/embodiment-2
- source: US9864165B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.01
- f_number: 2.82
- half_field_deg: 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 7.01 mm at f/2.82, with a half field of 17.2 degrees.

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
- Half field: 17.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.539 | air | stop |
| 2 | 1.686 | 0.902 | 1.544 / 55.9 | element 1, asphere |
| 3 | 33.669 | 0.2 | air | asphere |
| 4 | 25.778 | 0.48 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.604 | 0.82 | air | asphere |
| 6 | -150.369 | 0.393 | 1.65 / 21.4 | element 3, asphere |
| 7 | -7.076 | 0.393 | air | asphere |
| 8 | -5.194 | 0.3 | 1.535 / 55.7 | element 4, asphere |
| 9 | 77.399 | 0.999 | air | asphere |
| 10 | -2.513 | 0.566 | 1.535 / 55.7 | element 5, asphere |
| 11 | -3.823 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.683 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.2429 | 1.2327E-01 | -6.7246E-02 | 7.7497E-02 | -7.2101E-02 | 4.0658E-02 | -8.8108E-03 |
| 3 | -35.69 | -1.184E-01 | 2.9326E-01 | -4.2076E-01 | 4.214E-01 | -2.3188E-01 | 4.9883E-02 |
| 4 | -90 | -1.7225E-01 | 5.1492E-01 | -8.4676E-01 | 9.4727E-01 | -6.0545E-01 | 1.5449E-01 |
| 5 | 5.2455 | -9.815E-02 | 2.7713E-01 | -3.1811E-01 | 2.4628E-01 | -1.4301E-01 | 9.0578E-03 |
| 6 | -90 | -6.1368E-02 | 5.6028E-03 | 1.6829E-01 | -1.0807E-01 | 1.8915E-02 | 0 |
| 7 | -30.961 | -1.1799E-01 | 1.6919E-02 | 8.2853E-02 | 1.5261E-02 | -1.9074E-02 | 0 |
| 8 | 6.4184 | -9.9168E-02 | -1.6075E-01 | 2.5737E-01 | -4.2337E-02 | -6.6913E-02 | 2.6262E-02 |
| 9 | -90 | 3.7169E-03 | -1.1982E-01 | 2.0491E-01 | -1.2241E-01 | 3.1909E-02 | -3.203E-03 |
| 10 | 0.92207 | -3.3735E-02 | 3.4833E-02 | -1.2486E-02 | 9.8254E-03 | -3.5615E-03 | 4.538E-04 |
| 11 | 1.4504 | -7.1562E-02 | 3.2972E-02 | -1.0747E-02 | 3.0557E-03 | -4.9292E-04 | 2.2307E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.01 | mm | 0.028 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.23 | mm | 0.0258 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.42 | mm | 0.0914 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.09 | mm | 0.0727 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -16.14 | mm | 0.129 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
