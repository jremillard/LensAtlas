# Wide-angle lens, 6 elements, 2.81 mm, f/1.86

- lens: US10656383B2/embodiment-9
- source: US10656383B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.81
- f_number: 1.86
- half_field_deg: 49.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.81 mm at f/1.86, with a half field of 49.9 degrees.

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
- Half field: 49.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.12 | 0.343 | 1.545 / 56 | element 1, asphere |
| 2 | -2.536 | 0.032 | air | asphere |
| 3 | 1.397 | 0.278 | 1.584 / 28.2 | element 2, asphere |
| 4 | 1.294 | 0.211 | air | asphere |
| 5 | infinity | 0.123 | air | stop |
| 6 | 5.023 | 0.589 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.246 | -0.168 | air | asphere |
| 8 | infinity | 0.4 | air |  |
| 9 | -2.154 | 0.28 | 1.66 / 20.4 | element 4, asphere |
| 10 | -9.017 | 0.25 | air | asphere |
| 11 | -3.846 | 0.665 | 1.544 / 55.9 | element 5, asphere |
| 12 | -0.666 | 0.03 | air | asphere |
| 13 | 3.216 | 0.424 | 1.544 / 55.9 | element 6, asphere |
| 14 | 0.633 | 0.6 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -41.16 | 1.1654E-01 | -8.3571E-02 | 5.71E-02 | -2.3403E-02 | 5.2354E-03 | -5.0977E-04 | 0 |
| 2 | -62.026 | 9.4912E-02 | -7.7272E-02 | 8.2441E-02 | -5.3583E-02 | 1.6955E-02 | -2.0899E-03 | 0 |
| 3 | -1.8875 | 2.4592E-02 | -5.6331E-01 | 1.2874E+00 | -1.7094E+00 | 1.1806E+00 | -3.1363E-01 | 0 |
| 4 | -4.0443 | -1.5702E-01 | 7.3495E-01 | -3.1054E+00 | 8.4197E+00 | -1.2246E+01 | 7.603E+00 | 0 |
| 6 | -11.265 | -1.395E-02 | -7.2493E-02 | 2.2277E-01 | -6.583E-01 | 4.0942E-01 | 1.231E-01 | 0 |
| 7 | 0.70964 | -2.0008E-01 | -1.5141E-02 | 1.2715E-01 | -2.236E-01 | 4.0628E-02 | 5.2848E-03 | 5.9143E-02 |
| 9 | 1.5772 | -5.3674E-01 | 6.9861E-01 | -1.4189E+00 | 4.363E+00 | -7.45E+00 | 6.4482E+00 | -2.197E+00 |
| 10 | -16.091 | -4.4016E-01 | 7.0161E-01 | -1.1705E+00 | 1.9647E+00 | -2.1306E+00 | 1.2185E+00 | -2.7465E-01 |
| 11 | 4.1308 | -9.697E-02 | 2.0776E-01 | -4.5234E-01 | 6.7031E-01 | -5.4995E-01 | 2.2372E-01 | -3.4843E-02 |
| 12 | -3.9628 | -2.3065E-01 | 3.328E-01 | -4.0034E-01 | 3.1324E-01 | -1.2098E-01 | 1.9709E-02 | -7.9634E-04 |
| 13 | -5.5328 | -1.2686E-01 | 2.5341E-02 | -2.3152E-03 | 1.6897E-03 | -6.3541E-04 | 9.0597E-05 | -4.5497E-06 |
| 14 | -5.2875 | -8.3348E-02 | 3.1564E-02 | -1.0588E-02 | 2.4239E-03 | -3.45E-04 | 2.6907E-05 | -8.573E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.81 | mm | 0.0112 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 20.63 | mm | 0.165 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6895.66 | mm | 55.2 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.94 | mm | 0.0235 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.36 | mm | 0.0349 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.38 | mm | 0.011 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.54 | mm | 0.0123 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -6128.91): element 2 is nearly afocal (R 1.397/1.294),
  so the printed radii cannot reproduce -6895.66.
