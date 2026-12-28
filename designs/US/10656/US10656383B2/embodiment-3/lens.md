# Wide-angle lens, 6 elements, 2.71 mm, f/1.8

- lens: US10656383B2/embodiment-3
- source: US10656383B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.71
- f_number: 1.8
- half_field_deg: 48.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.71 mm at f/1.8, with a half field of 48.4 degrees.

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
- Half field: 48.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.571 | 0.357 | 1.584 / 28.2 | element 1, asphere |
| 2 | -3.536 | 0.03 | air | asphere |
| 3 | 1.742 | 0.338 | 1.634 / 23.8 | element 2, asphere |
| 4 | 1.798 | 0.216 | air | asphere |
| 5 | infinity | 0.093 | air | stop |
| 6 | 17.645 | 0.755 | 1.544 / 56 | element 3, asphere |
| 7 | -1.805 | 0.268 | air | asphere |
| 8 | -2.628 | 0.363 | 1.66 / 20.4 | element 4, asphere |
| 9 | 29.88 | 0.155 | air | asphere |
| 10 | 30.591 | 1.326 | 1.544 / 56 | element 5, asphere |
| 11 | -0.805 | 0.03 | air | asphere |
| 12 | 2.386 | 0.502 | 1.544 / 56 | element 6, asphere |
| 13 | 0.612 | 0.73 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.213 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -29.793 | 1.1654E-01 | -8.3571E-02 | 5.71E-02 | -2.3403E-02 | 5.2354E-03 | -5.0977E-04 | 0 |
| 2 | -67.989 | 9.4912E-02 | -7.7272E-02 | 8.2441E-02 | -5.3583E-02 | 1.6955E-02 | -2.0899E-03 | 0 |
| 3 | -0.82477 | -2.729E-02 | -1.6979E-01 | 4.1379E-01 | -5.3006E-01 | 3.2904E-01 | -6.7121E-02 | 0 |
| 4 | -2.0355 | -1.2079E-01 | 4.4229E-01 | -1.4558E+00 | 4.0083E+00 | -6.2109E+00 | 4.2203E+00 | 0 |
| 6 | 90 | -5.868E-02 | 2.1755E-01 | -1.271E+00 | 3.1694E+00 | -4.3063E+00 | 2.2617E+00 | 0 |
| 7 | -0.21601 | -1.6004E-01 | -1.2191E-01 | 5.765E-01 | -1.3667E+00 | 1.5789E+00 | -9.0174E-01 | 1.6589E-01 |
| 8 | 3.4586 | -4.1038E-01 | 4.2581E-01 | -7.6348E-01 | 1.1437E+00 | -7.281E-01 | 1.918E-01 | -1.2502E-02 |
| 9 | -90 | -2.8957E-01 | 3.2277E-01 | -3.9586E-01 | 3.3909E-01 | -1.4775E-01 | 3.0452E-02 | -2.2467E-03 |
| 10 | -87.976 | -3.4243E-02 | 5.7107E-02 | -1.044E-01 | 8.5837E-02 | -3.3587E-02 | 6.4097E-03 | -4.8528E-04 |
| 11 | -4.0731 | -1.3994E-01 | 1.3096E-01 | -7.5723E-02 | 2.3742E-02 | -2.9479E-03 | -4.6856E-06 | 1.6681E-05 |
| 12 | -9.1757 | -1.297E-01 | 7.813E-02 | -5.6266E-02 | 2.6401E-02 | -6.8175E-03 | 8.9492E-04 | -4.6673E-05 |
| 13 | -3.6725 | -5.385E-02 | 1.6658E-02 | -4.2912E-03 | 8.0007E-04 | -9.7948E-05 | 6.7245E-06 | -1.9305E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.71 | mm | 0.0108 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 129.21 | mm | 1.03 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 26.44 | mm | 0.212 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.64 | mm | 0.0291 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.46 | mm | 0.0117 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.68 | mm | 0.0134 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
