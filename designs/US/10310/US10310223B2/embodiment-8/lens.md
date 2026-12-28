# Miniature camera lens, 6 elements, 8.39 mm, f/2.1

- lens: US10310223B2/embodiment-8
- source: US10310223B2
- example: Embodiment 8, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.39
- f_number: 2.1
- half_field_deg: 18.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 8.39 mm at f/2.1, with a half field of 18.5 degrees.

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
- Half field: 18.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.574 | 1.245 | 1.535 / 55.8 | element 1, asphere |
| 2 | 60.76 | 0.069 | air | asphere |
| 3 | infinity | 0.081 | air | stop |
| 4 | -9.49 | 0.359 | 1.639 / 23.3 | element 2, asphere |
| 5 | -4.391 | 0.138 | air | asphere |
| 6 | 19.285 | 0.374 | 1.66 / 20.4 | element 3, asphere |
| 7 | 2.647 | 2.765 | air | asphere |
| 8 | 112.959 | 0.68 | 1.639 / 23.3 | element 4, asphere |
| 9 | -19.984 | 0.171 | air | asphere |
| 10 | 6.954 | 0.323 | 1.544 / 55.9 | element 5, asphere |
| 11 | -434.189 | 0.349 | air | asphere |
| 12 | -6.271 | 0.35 | 1.535 / 55.8 | element 6, asphere |
| 13 | 6.025 | 0.5 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.693 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.038598 | 1.6885E-04 | -9.0468E-06 | 3.9299E-06 | -3.2166E-06 | -6.2665E-07 | 0 | 0 |
| 2 | 90 | -4.0947E-03 | 3.5907E-03 | -1.2638E-03 | 3.022E-04 | -2.7291E-05 | 0 | 0 |
| 4 | -90 | -1.0201E-02 | 1.9274E-02 | -8.9724E-03 | 2.4348E-03 | -3.3916E-04 | 2.0581E-05 | 0 |
| 5 | -22.424 | 2.8291E-02 | -5.634E-03 | 2.3857E-03 | -1.1879E-03 | 3.4159E-04 | -3.2829E-05 | 0 |
| 6 | -90 | 2.6952E-02 | -2.2185E-02 | 1.0092E-02 | -3.3432E-03 | 7.7423E-04 | -8.2621E-05 | 0 |
| 7 | -0.42836 | -2.2009E-02 | 1.1966E-02 | -3.8808E-03 | 1.1482E-03 | 2.9616E-06 | 0 | 0 |
| 8 | -90 | -7.7227E-03 | 8.0785E-04 | -8.2678E-04 | 4.3941E-05 | 1.6866E-05 | 0 | 0 |
| 9 | 71.232 | -5.3755E-02 | 3.351E-02 | -1.5996E-02 | 4.6225E-03 | -7.9728E-04 | 7.1962E-05 | -2.22E-06 |
| 10 | -90 | -5.6413E-02 | 2.9369E-02 | -1.1402E-02 | 2.2174E-03 | -2.3878E-04 | 1.2759E-05 | -1.4697E-07 |
| 11 | 90 | -2.3597E-02 | 1.4146E-02 | -2.3102E-03 | -2.6825E-04 | 1.4224E-04 | -1.6909E-05 | 6.1765E-07 |
| 12 | 4.6232 | -5.3452E-02 | 3.1652E-02 | -6.9972E-03 | 9.3235E-04 | -7.2227E-05 | 2.8833E-06 | -5.0826E-08 |
| 13 | -62.04 | -3.7789E-02 | 1.3903E-02 | -3.2624E-03 | 4.0942E-04 | -3.0726E-05 | 2.1033E-06 | -1.1447E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.39 | mm | 0.0336 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.99 | mm | 0.0399 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.45 | mm | 0.0996 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.69 | mm | 0.0375 | printed | TABLE-US-00028 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 26.64 | mm | 0.213 | printed | TABLE-US-00028 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.59 | mm | 0.101 | printed | TABLE-US-00028 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.69 | mm | 0.0455 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
