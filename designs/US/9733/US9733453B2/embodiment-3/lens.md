# Miniature camera lens, 6 elements, 4.74 mm, f/2.2

- lens: US9733453B2/embodiment-3
- source: US9733453B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.74
- f_number: 2.2
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device, and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.74 mm at f/2.2, with a half field of 36.4 degrees.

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
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.956 | 0.701 | 1.544 / 55.9 | element 1, asphere |
| 2 | 19.528 | 0.045 | air | asphere |
| 3 | infinity | 0.032 | air | stop |
| 4 | 5.172 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.397 | 0.398 | air | asphere |
| 6 | 30.67 | 0.365 | 1.544 / 55.9 | element 3, asphere |
| 7 | 41.726 | 0.235 | air | asphere |
| 8 | 3.016 | 0.315 | 1.544 / 55.9 | element 4, asphere |
| 9 | 3.889 | 0.555 | air | asphere |
| 10 | -1.411 | 0.393 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.523 | 0.05 | air | asphere |
| 12 | 2.188 | 1.142 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.834 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.625 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.086729 | 1.6725E-03 | 2.19E-03 | -3.2743E-03 | -1.5989E-03 | 2.8519E-03 | -1.7944E-03 | 0 |
| 2 | 3 | -5.6043E-02 | 5.337E-02 | -3.1864E-02 | 6.1535E-03 | 2.5376E-04 | -3.5538E-04 | 0 |
| 4 | -15.49 | -1.019E-01 | 8.6736E-02 | -2.0543E-02 | -1.9651E-02 | 2.382E-02 | -7.2111E-03 | 0 |
| 5 | -6.3207 | -7.3839E-03 | 1.4285E-02 | 2.0993E-02 | -2.5055E-02 | 1.47E-02 | -2.7394E-04 | 0 |
| 6 | 3 | -7.8835E-03 | -4.3196E-02 | 3.241E-02 | -5.2262E-02 | 2.9588E-02 | 0 | 0 |
| 7 | 3 | -5.0116E-02 | 4.3814E-04 | -9.6348E-03 | -4.5452E-03 | 6.9418E-03 | 0 | 0 |
| 8 | -3.6054 | -7.1792E-02 | -9.5484E-03 | -2.9556E-03 | -1.8234E-03 | 2.0584E-03 | 2.1996E-03 | -1.0954E-03 |
| 9 | -1 | -2.1818E-02 | -2.3499E-02 | 5.2323E-03 | 2.8101E-03 | -8.3953E-04 | -5.5393E-05 | 0 |
| 10 | -8.2723 | -1.99E-02 | -3.6439E-04 | 1.3355E-02 | -4.7593E-03 | 3.5695E-05 | 1.1733E-04 | -6.4194E-06 |
| 11 | -0.73546 | 3.6913E-02 | -1.6036E-02 | 6.7622E-03 | 1.2158E-03 | -2.6598E-04 | -1.3702E-04 | 2.4006E-05 |
| 12 | -14.063 | -7.0662E-02 | 2.6141E-02 | -1.121E-02 | 3.7714E-03 | -7.0303E-04 | 6.6227E-05 | -2.5166E-06 |
| 13 | -5.4606 | -3.5878E-02 | 9.8724E-03 | -2.5913E-03 | 4.5718E-04 | -5.1376E-05 | 3.3528E-06 | -9.5884E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.74 | mm | 0.019 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.94 | mm | 0.0315 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.23 | mm | 0.0578 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 210.27 | mm | 1.68 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 21.9 | mm | 0.175 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 150.22 | mm | 1.2 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 172.78 | mm | 1.38 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14, A16 of surfaces 5, 6, 9,
  10 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated 170.366): long-focus meniscus; rounding of R11/R12 to
  3 decimals moves f by about 1% (table gives 170.4, printed 172.78).
