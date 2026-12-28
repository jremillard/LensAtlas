# Miniature camera lens, 5 elements, 2.94 mm, f/2.28

- lens: US9097877B2/embodiment-8
- source: US9097877B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.94
- f_number: 2.28
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 5 elements and 10 aspheric surfaces. The focal length is 2.94 mm at
f/2.28, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.073 | air | stop |
| 2 | 1.938 | 0.482 | 1.542 / 62.9 | element 1, asphere |
| 3 | infinity | 0.124 | air | asphere |
| 4 | 19.266 | 0.294 | 1.544 / 55.9 | element 2, asphere |
| 5 | -28.194 | 0.314 | air | asphere |
| 6 | -1.603 | 0.536 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.93 | 0.05 | air | asphere |
| 8 | -2.824 | 0.3 | 1.634 / 23.8 | element 4, asphere |
| 9 | 30.151 | 0.235 | air | asphere |
| 10 | 1.315 | 0.519 | 1.583 / 30.2 | element 5, asphere |
| 11 | 0.95 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.449 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.9334 | 7.145E-02 | 4.0897E-02 | -5.2942E-01 | -9.8043E-01 | 3.8295E+00 | -1.0101E+00 | -5.4552E+00 |
| 3 | 1 | -2.2135E-01 | -3.3388E-01 | -3.3395E-01 | 1.9062E+00 | -4.1868E+00 | 2.2554E+00 | 1.7976E+00 |
| 4 | 50 | -2.8589E-01 | -6.0649E-01 | -5.0799E-02 | -5.4365E-01 | 1.449E+00 | -1.808E+00 | 2.9826E+00 |
| 5 | -50 | -7.7378E-02 | -4.4545E-01 | -1.6735E-03 | 7.8956E-02 | 1.1753E-01 | -9.285E-02 | -3.1654E-03 |
| 6 | -2.6605 | 1.0682E-01 | -1.0289E-01 | -2.2289E-01 | 1.1504E-01 | 8.7674E-02 | 4.7907E-02 | -8.4203E-02 |
| 7 | -0.70224 | -5.4137E-02 | 9.7979E-02 | -3.2463E-02 | -1.3333E-02 | -4.8608E-03 | -6.8756E-04 | 4.6229E-02 |
| 8 | -1 | -5.4375E-01 | -1.0649E-01 | 1.572E-01 | 8.9115E-02 | 7.931E-03 | -1.3119E-02 | 1.1984E-03 |
| 9 | -50 | -5.2749E-01 | 2.0051E-01 | 1.0421E-02 | 2.2786E-02 | 2.5493E-03 | -7.5494E-03 | 4.7325E-04 |
| 10 | -8.203 | -1.7003E-01 | -5.9896E-02 | 1.1044E-01 | -4.5839E-02 | 6.2997E-03 | 0 | 0 |
| 11 | -4.5709 | -8.3413E-02 | 1.3913E-02 | -7.4153E-04 | -2.6314E-04 | 1.9469E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94 | mm | 0.0118 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.57 | mm | 0.0286 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 21.08 | mm | 0.169 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.06 | mm | 0.0325 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.3 | mm | 0.0984 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
