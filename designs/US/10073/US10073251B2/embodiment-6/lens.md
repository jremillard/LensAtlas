# Miniature camera lens, 6 elements, 3.88 mm, f/2

- lens: US10073251B2/embodiment-6
- source: US10073251B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.88 mm at f/2, with a half field of 36.2 degrees.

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
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.743 | 0.705 | 1.545 / 56 | element 1, asphere |
| 2 | -8.494 | 0.035 | air | asphere |
| 3 | -5.661 | 0.31 | 1.66 / 20.4 | element 2, asphere |
| 4 | 151.119 | 0.228 | air | asphere |
| 5 | infinity | 0.406 | air | stop |
| 6 | 8.404 | 0.32 | 1.66 / 20.4 | element 3, asphere |
| 7 | 4.894 | 0.201 | air | asphere |
| 8 | -4.284 | 0.33 | 1.584 / 28.2 | element 4, asphere |
| 9 | -6.025 | 0.048 | air | asphere |
| 10 | 1.217 | 0.34 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.597 | 0.399 | air | asphere |
| 12 | -8.291 | 0.555 | 1.544 / 55.9 | element 6, asphere |
| 13 | 3.913 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.205 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.45382 | -8.1627E-03 | 7.9195E-03 | -4.404E-02 | 6.0314E-02 | -5.3293E-02 | 1.4414E-02 | 0 |
| 2 | -90 | -5.9576E-02 | 1.4421E-01 | -2.3977E-01 | 2.0433E-01 | -9.1395E-02 | 1.651E-02 | 0 |
| 3 | 1.9958 | -1.1916E-02 | 1.3898E-01 | -2.4349E-01 | 2.3692E-01 | -1.1079E-01 | 2.1109E-02 | 0 |
| 4 | -90 | -9.3985E-03 | 6.5215E-03 | -6.5188E-03 | 4.3991E-03 | -1.35E-03 | 0 | 0 |
| 6 | -16.805 | -1.5359E-01 | -9.9244E-02 | 3.1238E-01 | -3.5031E-01 | 1.8461E-01 | 0 | 0 |
| 7 | 5.2031 | -2.0535E-02 | -4.7042E-01 | 7.2028E-01 | -6.4004E-01 | 2.6838E-01 | 0 | 0 |
| 8 | -0.30507 | 5.1961E-01 | -9.4847E-01 | 8.0282E-01 | -1.6635E-01 | -4.8211E-01 | 4.0437E-01 | -9.0955E-02 |
| 9 | -2.1357 | 1.1583E-02 | 1.0389E-01 | -1.1841E-01 | 3.7899E-02 | 6.3462E-04 | -1.7684E-03 | 0 |
| 10 | -0.99968 | -5.3595E-01 | 5.4402E-01 | -7.5407E-01 | 6.837E-01 | -3.3622E-01 | 8.3926E-02 | -8.373E-03 |
| 11 | -0.66866 | -1.8029E-01 | -4.8703E-03 | 5.6797E-02 | -3.7897E-02 | 1.0774E-02 | -1.3927E-03 | 6.7061E-05 |
| 12 | 4.4514 | -1.5181E-01 | 2.4606E-01 | -1.5437E-01 | 5.0161E-02 | -8.964E-03 | 8.421E-04 | -3.2653E-05 |
| 13 | -1.8444 | -1.639E-01 | 1.2322E-01 | -6.3668E-02 | 1.9693E-02 | -3.5393E-03 | 3.4204E-04 | -1.3671E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.72 | mm | 0.0218 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.26 | mm | 0.0661 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -18.42 | mm | 0.147 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -27.29 | mm | 0.218 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.15 | mm | 0.0572 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.81 | mm | 0.0385 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
