# Miniature camera lens, 7 elements, 6.07 mm, f/1.85

- lens: US11106011B2/embodiment-2
- source: US11106011B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.07
- f_number: 1.85
- half_field_deg: 22.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system,
imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 6.07 mm at f/1.85, with a half field of 22.2 degrees.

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
- Half field: 22.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.102 | 1.234 | 1.545 / 56 | element 1, asphere |
| 2 | -12.164 | 0.15 | air | asphere |
| 3 | -3.881 | 0.2 | 1.68 / 18.4 | element 2, asphere |
| 4 | -99.243 | 0.346 | air | asphere |
| 5 | infinity | -0.246 | air | stop |
| 6 | 3.162 | 0.291 | 1.553 / 43.1 | element 3, asphere |
| 7 | 3.417 | 0.218 | air | asphere |
| 8 | 6.401 | 0.312 | 1.669 / 19.4 | element 4, asphere |
| 9 | 9.598 | 0.982 | air | asphere |
| 10 | -73.037 | 0.22 | 1.669 / 19.4 | element 5, asphere |
| 11 | 3.61 | 0.085 | air | asphere |
| 12 | 8.259 | 0.58 | 1.544 / 56 | element 6, asphere |
| 13 | 2.771 | 0.05 | air | asphere |
| 14 | 2.336 | 0.534 | 1.66 / 20.4 | element 7, asphere |
| 15 | 5.543 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.837 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.2612 | 1.2397E-02 | -8.652E-06 | 5.786E-04 | -1.9526E-04 | 7.6078E-06 | 0 | 0 |
| 2 | 35.922 | 8.228E-02 | -5.3796E-02 | 1.9921E-02 | -3.8656E-03 | 3.2028E-04 | 0 | 0 |
| 3 | -49.178 | 2.393E-01 | -2.0546E-01 | 9.5266E-02 | -2.2277E-02 | 2.0755E-03 | 0 | 0 |
| 4 | 90 | 2.9672E-01 | -1.5298E-01 | -2.9699E-02 | 6.5494E-02 | -1.7053E-02 | 0 | 0 |
| 6 | -62.015 | 1.6356E-01 | -4.6231E-02 | -8.3804E-02 | 7.5777E-02 | -1.4953E-02 | -1.2857E-03 | 0 |
| 7 | -32.088 | 6.1535E-02 | -2.9709E-04 | -5.7981E-02 | 4.0629E-02 | -9.047E-03 | 0 | 0 |
| 8 | 6.6362 | 8.3082E-03 | -4.251E-03 | -4.1932E-03 | -1.7947E-03 | 8.3887E-04 | 0 | 0 |
| 9 | -43.525 | -2.4943E-03 | -3.7914E-03 | -5.9827E-03 | -1.0526E-03 | 7.139E-05 | 0 | 0 |
| 10 | 90 | -2.9037E-01 | 3.897E-01 | -5.7975E-01 | 3.8991E-01 | -8.7469E-02 | -6.3956E-02 | 3.4165E-02 |
| 11 | -78.877 | -3.3896E-01 | 5.83E-01 | -8.1288E-01 | 6.6174E-01 | -3.1189E-01 | 7.6939E-02 | -7.0655E-03 |
| 12 | -90 | -2.9057E-01 | 4.1739E-01 | -4.8027E-01 | 3.3537E-01 | -1.2401E-01 | 1.8285E-02 | 0 |
| 13 | -47.915 | -3.1947E-02 | 1.3151E-02 | -1.2673E-02 | 4.1906E-03 | -4.9106E-04 | -1.0879E-06 | 0 |
| 14 | -24.323 | -8.7716E-02 | 6.8277E-02 | -3.7036E-02 | 9.9832E-03 | -9.6222E-04 | -4.7387E-05 | 9.9129E-06 |
| 15 | 4.8454 | -1.2466E-01 | 6.0322E-02 | -2.5477E-02 | 7.7691E-03 | -1.6514E-03 | 2.2258E-04 | -1.3953E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.07 | mm | 0.0243 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.94 | mm | 0.0475 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 54.55 | mm | 0.436 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 27.64 | mm | 0.221 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.13 | mm | 0.041 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.96 | mm | 0.0637 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 5.74 | mm | 0.0459 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
