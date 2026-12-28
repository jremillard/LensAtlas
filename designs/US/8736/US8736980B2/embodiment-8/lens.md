# Wide-angle lens, 5 elements, 1.58 mm, f/2.8

- lens: US8736980B2/embodiment-8
- source: US8736980B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.58
- f_number: 2.8
- half_field_deg: 48
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It has 5
elements and 10 aspheric surfaces. The focal length is 1.58 mm at f/2.8, with a half field of 48
degrees.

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
- Half field: 48.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.792 | 0.696 | 1.634 / 23.8 | element 1, asphere |
| 2 | -52.92 | 0.285 | air | asphere |
| 3 | 5.752 | 0.23 | 1.535 / 56.3 | element 2, asphere |
| 4 | 8.312 | 0.025 | air | asphere |
| 5 | infinity | 0.126 | air | stop |
| 6 | 4.435 | 0.632 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.651 | 0.239 | air | asphere |
| 8 | -0.315 | 0.23 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.943 | 0.03 | air | asphere |
| 10 | 0.491 | 0.566 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.019 | 0.5 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 9.5937E-02 | -3.856E-02 | 7.6108E-03 | 9.1143E-03 | -6.141E-03 | 1.4205E-03 | 0 |
| 2 | 2 | 1.4372E-01 | -9.4035E-02 | -2.7431E-01 | 1.2968E+00 | -1.8324E+00 | 1.0217E+00 | 0 |
| 3 | -4.4304 | -6.8322E-01 | -1.2702E+00 | 1.6055E+01 | -4.7069E+01 | 3.5927E+01 | 8.6277E-07 | 0 |
| 4 | -20 | -1.0959E+00 | -1.5497E+00 | 5.1514E+01 | -2.5877E+02 | 3.7781E+01 | 4.2245E-08 | 0 |
| 6 | -20 | -1.0362E+00 | 1.2222E+00 | -3.8235E+01 | 2.5494E+02 | -6.365E+02 | 8.1414E+02 | 0 |
| 7 | -6.5225 | -2.8509E+00 | 8.1861E+00 | -2.2148E+01 | 3.3829E+01 | -3.8392E+01 | 4.159E+01 | 0 |
| 8 | -3.555 | -3.258E+00 | 1.9331E+01 | -5.7054E+01 | 9.6575E+01 | -7.7877E+01 | 1.3346E+01 | 0 |
| 9 | -0.19704 | -7.4863E-01 | 6.8557E+00 | -1.5888E+01 | 2.0758E+01 | -1.4786E+01 | 4.4427E+00 | 0 |
| 10 | -6.7304 | 1.551E-02 | -4.6332E-01 | 7.9262E-01 | -8.0469E-01 | 4.7195E-01 | -1.4145E-01 | 1.6734E-02 |
| 11 | -0.78078 | -3.0062E-01 | -2.0409E-01 | 5.8901E-01 | -6.0781E-01 | 3.2686E-01 | -9.1907E-02 | 1.0603E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.58 | mm | 0.00632 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -39.09 | mm | 0.313 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 33.88 | mm | 0.271 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.09 | mm | 0.00872 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.86 | mm | 0.00688 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.26 | mm | 0.0101 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
