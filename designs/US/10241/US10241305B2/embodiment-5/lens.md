# Miniature camera lens, 6 elements, 3.76 mm, f/1.69

- lens: US10241305B2/embodiment-5
- source: US10241305B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.76
- f_number: 1.69
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.76 mm at f/1.69, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.471 | air | stop |
| 2 | 1.609 | 0.614 | 1.545 / 56.1 | element 1, asphere |
| 3 | 5.16 | 0.238 | air | asphere |
| 4 | 5.63 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.776 | 0.101 | air | asphere |
| 6 | infinity | 0.088 | air |  |
| 7 | 4.781 | 0.474 | 1.544 / 56 | element 3, asphere |
| 8 | -8.149 | 0.112 | air | asphere |
| 9 | -6.339 | 0.428 | 1.66 / 20.4 | element 4, asphere |
| 10 | 6.889 | 0.176 | air | asphere |
| 11 | 4.775 | 0.659 | 1.614 / 26 | element 5, asphere |
| 12 | -1.471 | 0.235 | air | asphere |
| 13 | -5.627 | 0.32 | 1.584 / 28.2 | element 6, asphere |
| 14 | 1.28 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.359 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.37534 | 1.1327E-02 | 1.4631E-02 | -5.5183E-03 | 9.6629E-03 | -2.5729E-03 | 1.9754E-03 | 0 |
| 3 | -33.671 | -1.8038E-02 | -3.8154E-03 | 1.1631E-01 | -2.1617E-01 | 1.8849E-01 | -6.698E-02 | 0 |
| 4 | -90 | -2.18E-01 | 1.1976E-01 | 1.6643E-01 | -3.5207E-01 | 2.5379E-01 | -7.6095E-02 | 0 |
| 5 | -13.644 | -2.2316E-01 | 1.5365E-01 | -4.7849E-03 | 5.5366E-02 | -1.6629E-01 | 9.2783E-02 | 0 |
| 7 | -19.892 | -5.3211E-02 | -9.8643E-02 | -8.8624E-02 | 4.1147E-01 | -4.835E-01 | 1.8633E-01 | 0 |
| 8 | 40.333 | -6.1384E-02 | -5.5804E-02 | -5.8728E-02 | 1.8222E-01 | -1.6112E-01 | 4.7679E-02 | 0 |
| 9 | 26.752 | -2.6609E-01 | 4.1089E-01 | -8.9183E-01 | 1.6359E+00 | -1.788E+00 | 1.0289E+00 | -2.4131E-01 |
| 10 | -90 | -2.9047E-01 | 2.3593E-01 | -3.5895E-01 | 5.6493E-01 | -5.0181E-01 | 2.2218E-01 | -3.7819E-02 |
| 11 | -7.8076 | -6.0301E-02 | 1.4583E-02 | -3.545E-01 | 5.8382E-01 | -4.3338E-01 | 1.5558E-01 | -2.1579E-02 |
| 12 | -6.7798 | 1.2898E-01 | -1.668E-01 | -1.9075E-02 | 1.0642E-01 | -5.5772E-02 | 1.1775E-02 | -9.1599E-04 |
| 13 | -63.551 | -1.5906E-01 | -9.8366E-02 | 1.1967E-01 | -3.0392E-02 | -6.4868E-04 | 1.1766E-03 | -1.1807E-04 |
| 14 | -7.7097 | -1.6541E-01 | 8.9961E-02 | -3.3577E-02 | 8.4557E-03 | -1.4034E-03 | 1.3221E-04 | -5.0776E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.76 | mm | 0.015 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.04 | mm | 0.0323 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.58 | mm | 0.0686 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.61 | mm | 0.0449 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.94 | mm | 0.0395 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.91 | mm | 0.0153 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.75 | mm | 0.014 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
