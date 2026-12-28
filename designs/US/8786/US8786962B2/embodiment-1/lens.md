# Miniature camera lens, 5 elements, 4.12 mm, f/2.46

- lens: US8786962B2/embodiment-1
- source: US8786962B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.12
- f_number: 2.46
- half_field_deg: 34.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing system". It has
5 elements and 10 aspheric surfaces. The focal length is 4.12 mm at f/2.46, with a half field of
34.4 degrees.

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
- Half field: 34.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.236 | air | stop |
| 2 | 1.49021 | 0.532 | 1.544 / 55.9 | element 1, asphere |
| 3 | 11.3311 | 0.161 | air | asphere |
| 4 | 5.0283 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.91706 | 0.278 | air | asphere |
| 6 | 10.6265 | 0.302 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.5876 | 0.433 | air | asphere |
| 8 | -0.88828 | 0.31 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.09992 | 0.174 | air | asphere |
| 10 | 2.13692 | 0.834 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.77066 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.627 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0882368 | -9.49026E-05 | 1.47005E-02 | -9.90199E-02 | 1.88222E-01 | -1.76773E-01 | 1.58427E-02 | 0 |
| 3 | 14.3813 | -8.94813E-02 | 1.11182E-01 | -1.27401E-01 | -7.96151E-03 | 4.63379E-03 | -9.53415E-03 | 0 |
| 4 | -30.8812 | -2.38188E-01 | 4.7023E-01 | -4.86212E-01 | 1.84972E-01 | -6.53358E-03 | 1.59569E-02 | 0 |
| 5 | -9.11873 | -8.76965E-02 | 3.63516E-01 | -3.50489E-01 | 1.83133E-01 | -3.03684E-03 | -1.27106E-02 | 0 |
| 6 | 6.23829 | -7.28141E-02 | -1.17823E-01 | 2.32438E-01 | -1.37703E-02 | -2.76493E-01 | 3.4561E-01 | -1.5563E-01 |
| 7 | -100 | -1.16227E-02 | -1.21691E-01 | 1.74021E-01 | -3.38359E-02 | 6.44453E-04 | -1.21573E-04 | 0 |
| 8 | -3.12516 | 1.33181E-01 | -4.13386E-01 | 4.56595E-01 | -1.52967E-01 | 1.04527E-02 | -8.71682E-03 | 1.12974E-03 |
| 9 | -0.603526 | 1.78308E-01 | -1.29284E-01 | 4.24394E-02 | 6.03634E-02 | -7.83357E-03 | -2.04666E-02 | 5.30103E-03 |
| 10 | -15.4678 | -1.62775E-01 | 5.33275E-02 | -1.1899E-02 | 1.61749E-03 | 5.32732E-04 | -1.68601E-04 | 3.27417E-06 |
| 11 | -9.23752 | -8.60366E-02 | 2.65098E-02 | -8.12E-03 | 1.56011E-03 | -1.76634E-04 | 7.60865E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.12 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.99 | mm | 0.0399 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.77 | mm | 0.0542 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.84 | mm | 0.135 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -96.09 | mm | 0.769 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
