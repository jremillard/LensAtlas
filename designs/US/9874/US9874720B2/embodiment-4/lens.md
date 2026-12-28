# Miniature camera lens, 5 elements, 4.2 mm, f/2.02

- lens: US9874720B2/embodiment-4
- source: US9874720B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 2.02
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system, image
capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 4.2 mm at f/2.02, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.417 | air | stop |
| 2 | 1.419 | 0.637 | 1.544 / 55.9 | element 1, asphere |
| 3 | 12.648 | 0.042 | air | asphere |
| 4 | 42.726 | 0.231 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.787 | 0.352 | air | asphere |
| 6 | -24.176 | 0.422 | 1.639 / 23.5 | element 3, asphere |
| 7 | -21.76 | 0.478 | air | asphere |
| 8 | 3.1 | 0.3 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.583 | 0.425 | air | asphere |
| 10 | 2.19 | 0.718 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.612 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.423 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.9476 | 1.5297E-01 | 3.1489E-02 | -2.1796E-01 | 2.9932E-01 | -1.4745E-01 | 0 | 0 |
| 3 | 89.901 | -2.1027E-01 | 4.0102E-01 | -3.1333E-01 | 7.0404E-02 | -5.833E-03 | 0 | 0 |
| 4 | -20.38 | -2.465E-01 | 6.6342E-01 | -6.6259E-01 | 3.2112E-01 | -4.1919E-02 | 0 | 0 |
| 5 | -28.496 | -2.2997E-02 | 3.2066E-01 | -3.32E-01 | 1.0412E-01 | 1.3084E-01 | 0 | 0 |
| 6 | 34.515 | -1.5694E-01 | 9.573E-02 | -3.193E-01 | 7.3215E-01 | -7.9272E-01 | 3.6953E-01 | 0 |
| 7 | 53.708 | -1.5089E-01 | 1.3885E-01 | -2.962E-01 | 4.7549E-01 | -3.7435E-01 | 1.3433E-01 | 0 |
| 8 | -89.984 | 2.2868E-02 | -1.4897E-01 | 4.7563E-02 | 3.0241E-02 | -4.7233E-02 | 1.4791E-02 | 0 |
| 9 | -88.257 | 5.5897E-03 | -9.3236E-02 | 6.8103E-02 | -3.4918E-02 | 1.0767E-02 | -1.3291E-03 | -6.6516E-06 |
| 10 | -29.545 | -1.5191E-01 | 2.6556E-02 | 1.1409E-02 | -5.0152E-03 | 7.2775E-04 | -3.9272E-05 | 1.8507E-07 |
| 11 | -8.3226 | -9.0796E-02 | 3.3934E-02 | -1.3919E-02 | 4.1787E-03 | -7.8191E-04 | 7.962E-05 | -3.2945E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.88 | mm | 0.023 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.52 | mm | 0.0522 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 319.05 | mm | 2.55 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -31.33 | mm | 0.251 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.15 | mm | 0.161 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
