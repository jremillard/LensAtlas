# Miniature camera lens, 5 elements, 5.7 mm, f/2.82

- lens: US9864165B2/embodiment-1
- source: US9864165B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.7
- f_number: 2.82
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 5.7 mm at f/2.82, with a half field of 21 degrees.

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
- Half field: 21.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.402 | air | stop |
| 2 | 1.421 | 0.673 | 1.544 / 55.9 | element 1, asphere |
| 3 | 15.382 | 0.2 | air | asphere |
| 4 | -56.204 | 0.36 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.634 | 0.56 | air | asphere |
| 6 | 5.479 | 0.387 | 1.65 / 21.4 | element 3, asphere |
| 7 | 226.723 | 0.489 | air | asphere |
| 8 | -4.855 | 0.3 | 1.535 / 55.7 | element 4, asphere |
| 9 | -13.426 | 0.704 | air | asphere |
| 10 | -2.552 | 0.376 | 1.535 / 55.7 | element 5, asphere |
| 11 | -10.336 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.589 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.5439 | 1.4375E-01 | -6.0563E-02 | 7.648E-02 | -7.3668E-02 | 4.0333E-02 | -7.906E-03 |
| 3 | -15.364 | -1.14E-01 | 2.7274E-01 | -4.2547E-01 | 4.2317E-01 | -2.2949E-01 | 5.098E-02 |
| 4 | -90 | -1.6725E-01 | 5.202E-01 | -8.4969E-01 | 9.4347E-01 | -6.0549E-01 | 1.5907E-01 |
| 5 | 5.3973 | -8.6043E-02 | 3.1738E-01 | -3.0109E-01 | 2.5742E-01 | -1.3847E-01 | 6.1861E-03 |
| 6 | -44.14 | -3.6838E-02 | 1.8101E-02 | 1.6749E-01 | -1.1186E-01 | 1.9407E-02 | 0 |
| 7 | -90 | -1.0293E-01 | 3.9109E-02 | 8.8015E-02 | 1.7266E-02 | -1.8915E-02 | 0 |
| 8 | 8.329 | -1.088E-01 | -1.6852E-01 | 2.6037E-01 | -3.9952E-02 | -6.7074E-02 | 2.4964E-02 |
| 9 | 82.748 | 1.649E-02 | -1.2161E-01 | 2.0451E-01 | -1.2256E-01 | 3.1877E-02 | -3.2024E-03 |
| 10 | 0.93541 | -1.0835E-02 | 3.2065E-02 | -1.2601E-02 | 9.784E-03 | -3.5677E-03 | 4.5561E-04 |
| 11 | 12.006 | -7.8244E-02 | 3.4103E-02 | -1.1536E-02 | 3.0066E-03 | -4.6566E-04 | 3.5349E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.83 | mm | 0.0226 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.86 | mm | 0.0309 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.64 | mm | 0.0691 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.39 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.44 | mm | 0.0515 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
