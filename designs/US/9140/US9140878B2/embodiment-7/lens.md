# Miniature camera lens, 6 elements, 4.17 mm, f/2.51

- lens: US9140878B2/embodiment-7
- source: US9140878B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.17
- f_number: 2.51
- half_field_deg: 40.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly
and image capturing device". It has 6 elements and 12 aspheric surfaces. The focal length is 4.17 mm
at f/2.51, with a half field of 40.3 degrees.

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
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.911 | 0.523 | 1.542 / 62.9 | element 1, asphere |
| 2 | 15.847 | 0.019 | air | asphere |
| 3 | infinity | 0.344 | air | stop |
| 4 | -3.149 | 0.22 | 1.639 / 23.5 | element 2, asphere |
| 5 | -24.288 | 0.163 | air | asphere |
| 6 | 3.346 | 0.568 | 1.544 / 55.9 | element 3, asphere |
| 7 | 22.474 | 0.107 | air | asphere |
| 8 | -7.055 | 0.3 | 1.514 / 56.8 | element 4, asphere |
| 9 | -18.586 | 0.377 | air | asphere |
| 10 | 12.998 | 0.704 | 1.544 / 55.9 | element 5, asphere |
| 11 | -2.08 | 0.343 | air | asphere |
| 12 | -25.289 | 0.6 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.385 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.216 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.6488 | 1.0818E-01 | -3.7185E-02 | -5.9644E-02 | 1.2971E-01 | -1.1721E-01 | 3.9062E-02 | -7.1024E-03 |
| 2 | -50 | -2.6761E-03 | -8.0264E-02 | 2.4086E-01 | -4.6822E-01 | 3.7458E-01 | -6.7257E-02 | -4.711E-02 |
| 4 | -15.879 | 1.0105E-01 | -1.8312E-01 | 3.874E-01 | -6.0997E-01 | 4.6568E-01 | -1.0021E-01 | -3.1033E-02 |
| 5 | -9.3905 | 1.4293E-01 | -1.372E-01 | 2.3025E-01 | -2.7996E-01 | 1.8059E-01 | -3.3333E-02 | -7.4208E-03 |
| 6 | 5.3383 | -8.9683E-02 | 2.5138E-02 | -2.2385E-01 | 5.2443E-01 | -6.8589E-01 | 4.3564E-01 | -1.0212E-01 |
| 7 | 49.004 | -3.3068E-02 | -3.9538E-02 | -1.1142E-01 | 1.5886E-01 | -9.9176E-02 | 2.9434E-02 | -1.7119E-03 |
| 8 | -0.10978 | 4.8224E-02 | -2.3583E-01 | 4.0917E-01 | -3.9422E-01 | 2.2889E-01 | -7.2012E-02 | 9.1979E-03 |
| 9 | 2.7252 | 6.1337E-02 | -3.1594E-01 | 5.3375E-01 | -4.1335E-01 | 1.6982E-01 | -3.6339E-02 | 3.1717E-03 |
| 10 | 23.826 | 8.6038E-02 | -1.9908E-01 | 1.6825E-01 | -8.8805E-02 | 2.9708E-02 | -5.8726E-03 | 5.1123E-04 |
| 11 | -10.831 | 6.347E-03 | -7.1768E-02 | 3.7874E-02 | -1.1981E-02 | 4.042E-03 | -8.6732E-04 | 6.9938E-05 |
| 12 | -50 | -1.6231E-01 | -1.0414E-02 | 2.5919E-02 | -3.4446E-03 | -7.5817E-04 | 2.0647E-04 | -1.3013E-05 |
| 13 | -6.3068 | -7.6111E-02 | 2.463E-02 | -5.2396E-03 | 6.0354E-04 | -2.0972E-05 | -2.7343E-06 | 2.2063E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.17 | mm | 0.0167 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.95 | mm | 0.0316 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.68 | mm | 0.0454 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.15 | mm | 0.0572 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -22.34 | mm | 0.179 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.35 | mm | 0.0268 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.44 | mm | 0.0195 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
