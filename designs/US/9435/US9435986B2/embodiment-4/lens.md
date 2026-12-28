# Miniature camera lens, 7 elements, 4.61 mm, f/2.3

- lens: US9435986B2/embodiment-4
- source: US9435986B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.61
- f_number: 2.3
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4.61 mm at f/2.3, with a
half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.38967 | 0.633 | 1.544 / 55.9 | element 1, asphere |
| 2 | 48.8381 | 0.047 | air | asphere |
| 3 | 8.7124 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 4 | 4.5373 | 0.091 | air | asphere |
| 5 | infinity | 0.208 | air | stop |
| 6 | -12.4717 | 0.237 | 1.64 / 23.3 | element 3, asphere |
| 7 | -48.3175 | 0.222 | air | asphere |
| 8 | 6.1789 | 0.462 | 1.544 / 55.9 | element 4, asphere |
| 9 | -16.8467 | 0.521 | air | asphere |
| 10 | -1.09758 | 0.28 | 1.65 / 21.4 | element 5, asphere |
| 11 | -1.52459 | 0.035 | air | asphere |
| 12 | 4.3557 | 0.802 | 1.544 / 55.9 | element 6, asphere |
| 13 | -2.70615 | 0.504 | air | asphere |
| 14 | -4.0282 | 0.703 | 1.535 / 56.3 | element 7, asphere |
| 15 | 2.55993 | 0.5 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.315 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.5761 | -7.07207E-03 | -1.73645E-02 | 2.79532E-02 | -3.14039E-02 | 1.74531E-02 | -4.70458E-03 |
| 2 | 0 | -2.87756E-02 | 7.01684E-02 | -4.79826E-02 | -9.04108E-04 | 1.24907E-02 | -3.6663E-03 |
| 3 | 22.4432 | -9.04706E-02 | 1.09158E-01 | -7.54503E-02 | 9.41003E-03 | 1.80847E-02 | -5.00907E-03 |
| 4 | -9.8161 | -6.10678E-02 | 3.92193E-02 | -9.10816E-03 | -1.62587E-02 | 1.36062E-02 | 1.38208E-03 |
| 6 | 0 | -4.44285E-02 | -2.89024E-03 | 3.4502E-03 | -1.87971E-02 | 0 | 0 |
| 7 | 0 | -6.62324E-02 | 2.37827E-02 | -3.96313E-03 | -1.35674E-02 | -4.41316E-04 | 3.73746E-04 |
| 8 | -29.615 | -7.68638E-02 | 1.57132E-04 | 6.90401E-03 | -1.61108E-03 | -2.05109E-04 | 1.46854E-04 |
| 9 | -20 | -5.17014E-02 | -3.08132E-02 | 6.97349E-03 | 1.31243E-03 | 0 | 0 |
| 10 | -2.26652 | 1.10874E-01 | -1.74659E-01 | 9.48529E-02 | -4.06977E-02 | 1.37104E-02 | -2.37068E-03 |
| 11 | -4.54917 | 1.52213E-02 | -5.08872E-02 | 2.77209E-02 | -1.11489E-02 | 2.97559E-03 | -2.24668E-04 |
| 12 | 1.18222 | -6.34381E-02 | 2.49561E-02 | -7.40096E-03 | 5.43575E-04 | -2.86123E-05 | 1.63381E-05 |
| 13 | -4.28114 | 7.42374E-03 | -8.55673E-03 | 8.95202E-03 | -3.66943E-03 | 5.9293E-04 | -2.99776E-05 |
| 14 | -1.42975 | -4.49002E-02 | 7.09692E-03 | -3.08539E-04 | 1.94081E-05 | 7.86735E-06 | -6.29814E-07 |
| 15 | -11.4325 | -2.28851E-02 | 3.88514E-03 | -6.48704E-04 | 5.58332E-05 | -1.82732E-06 | -9.15485E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.61 | mm | 0.0184 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.6 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.14 | mm | 0.121 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -26.34 | mm | 0.211 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.37 | mm | 0.067 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.13 | mm | 0.065 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.82 | mm | 0.0226 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
