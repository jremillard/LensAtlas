# Miniature camera lens, 6 elements, 3.59 mm, f/2

- lens: US8743483B2/embodiment-1
- source: US8743483B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.59
- f_number: 2
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.59 mm at f/2, with a half field of
38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.746 | 0.25 | 1.64 / 23.3 | element 1, asphere |
| 2 | 1.244 | 0.288 | air | asphere |
| 3 | infinity | -0.218 | air | stop |
| 4 | 1.589 | 0.549 | 1.544 / 55.9 | element 2, asphere |
| 5 | -8.745 | 0.794 | air | asphere |
| 6 | -2.326 | 0.26 | 1.64 / 23.3 | element 3, asphere |
| 7 | -5.117 | 0.09 | air | asphere |
| 8 | 1.59 | 0.25 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.826 | 0.214 | air | asphere |
| 10 | -47.176 | 0.332 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.89 | 0.151 | air | asphere |
| 12 | 1.958 | 0.448 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.888 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.1131 | -5.9422E-02 | -2.2999E-02 | 4.2931E-02 | -9.104E-02 | 7.9903E-02 | -2.5209E-02 | 0 |
| 2 | -0.79205 | -1.6597E-01 | -2.3166E-03 | 9.5336E-02 | -2.3585E-01 | 2.7291E-01 | -1.1856E-01 | 0 |
| 4 | -1.5506 | -1.9132E-02 | -1.3944E-03 | 3.2381E-03 | 2.8567E-02 | -1.9231E-02 | 0 | 0 |
| 5 | 1.8589 | -4.3281E-02 | 2.9578E-02 | -7.976E-02 | 1.1884E-01 | -5.6474E-02 | 0 | 0 |
| 6 | 3.1166 | -1.3482E-02 | -1.727E-02 | -1.687E-01 | 6.3652E-01 | -5.3656E-01 | 1.5072E-01 | 0 |
| 7 | -11.417 | -1.0575E-01 | -1.6497E-01 | 2.5136E-01 | -6.954E-02 | 1.2719E-02 | -7.9551E-03 | 0 |
| 8 | -1.8258 | -4.9072E-02 | -1.6766E-01 | 1.2466E-01 | -1.6547E-02 | -1.7143E-02 | 5.251E-03 | 0 |
| 9 | -7.5003 | 1.7744E-01 | -3.5637E-01 | 1.8421E-01 | 4.072E-03 | -4.0545E-02 | 1.4387E-02 | -1.5688E-03 |
| 10 | -19.909 | 3.6564E-01 | -3.4277E-01 | 1.3101E-01 | -1.4462E-02 | -7.4273E-03 | 2.8249E-03 | -2.8573E-04 |
| 11 | -4.5508 | 4.2766E-01 | -2.7471E-01 | 7.9331E-02 | -8.1307E-03 | -1.0793E-03 | 3.0689E-04 | -1.7869E-05 |
| 12 | -8.2995 | -1.8338E-01 | 5.5724E-02 | 1.881E-02 | -1.4738E-02 | 3.4387E-03 | -3.522E-04 | 1.3172E-05 |
| 13 | -4.2575 | -1.604E-01 | 9.5058E-02 | -4.0427E-02 | 1.1003E-02 | -1.8354E-03 | 1.7417E-04 | -7.254E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.59 | mm | 0.0144 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.4 | mm | 0.0672 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.52 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.92 | mm | 0.0554 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16.49 | mm | 0.132 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.61 | mm | 0.0289 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.56 | mm | 0.0285 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
