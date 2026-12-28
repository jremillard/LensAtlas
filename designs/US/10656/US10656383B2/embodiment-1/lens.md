# Wide-angle lens, 6 elements, 2.73 mm, f/1.75

- lens: US10656383B2/embodiment-1
- source: US10656383B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.73
- f_number: 1.75
- half_field_deg: 49
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.73 mm at f/1.75, with a half field of 49 degrees.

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
- Half field: 49.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.954 | 0.343 | 1.545 / 56 | element 1, asphere |
| 2 | -2.277 | 0.03 | air | asphere |
| 3 | 1.62 | 0.286 | 1.584 / 28.2 | element 2, asphere |
| 4 | 1.448 | 0.248 | air | asphere |
| 5 | infinity | 0.093 | air | stop |
| 6 | 9.061 | 0.735 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.854 | 0.249 | air | asphere |
| 8 | -2.344 | 0.28 | 1.66 / 20.4 | element 4, asphere |
| 9 | -12.197 | 0.325 | air | asphere |
| 10 | -4.568 | 0.837 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.838 | 0.03 | air | asphere |
| 12 | 3.915 | 0.68 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.798 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.202 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -27.773 | 1.1654E-01 | -8.3571E-02 | 5.71E-02 | -2.3403E-02 | 5.2354E-03 | -5.0977E-04 | 0 |
| 2 | -51.205 | 9.4912E-02 | -7.7272E-02 | 8.2441E-02 | -5.3583E-02 | 1.6955E-02 | -2.0899E-03 | 0 |
| 3 | -1.3031 | 9.9764E-02 | -7.1587E-01 | 1.5791E+00 | -2.044E+00 | 1.3601E+00 | -3.476E-01 | 0 |
| 4 | -3.661 | -1.8903E-01 | 9.0413E-01 | -3.1956E+00 | 7.3047E+00 | -9.3193E+00 | 5.1606E+00 | 0 |
| 6 | 43.226 | -3.6408E-02 | 4.3194E-02 | -3.6047E-01 | 9.1283E-01 | -1.4503E+00 | 8.5756E-01 | 0 |
| 7 | -0.64021 | -1.1232E-01 | -2.7144E-01 | 1.1168E+00 | -2.7321E+00 | 3.6644E+00 | -2.6098E+00 | 7.5698E-01 |
| 8 | 2.5402 | -2.99E-01 | 7.7957E-02 | 1.799E-01 | -6.7326E-01 | 1.1892E+00 | -7.8016E-01 | 1.73E-01 |
| 9 | 13.303 | -2.0158E-01 | 1.7418E-01 | -2.1774E-01 | 2.0072E-01 | -1.1762E-01 | 5.514E-02 | -1.247E-02 |
| 10 | 3.3348 | 1.3143E-02 | -1.687E-02 | 3.1928E-02 | -4.8341E-02 | 3.2475E-02 | -9.1933E-03 | 9.3023E-04 |
| 11 | -3.6897 | -2.0034E-01 | 2.2247E-01 | -1.8878E-01 | 1.2229E-01 | -4.6454E-02 | 9.1016E-03 | -7.152E-04 |
| 12 | -2.5219 | -1.0076E-01 | 4.2101E-02 | -1.1375E-02 | 2.3476E-03 | -3.7709E-04 | 3.7517E-05 | -1.5775E-06 |
| 13 | -4.5314 | -4.8657E-02 | 1.7978E-02 | -4.8074E-03 | 8.2551E-04 | -8.6229E-05 | 4.9223E-06 | -1.1884E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.73 | mm | 0.0109 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.47 | mm | 0.124 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -59.85 | mm | 0.479 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.45 | mm | 0.0356 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.75 | mm | 0.014 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated -60.3513): element 2 is a weak meniscus (R
  1.620/1.448); rounding of the printed radii accounts for -60.35 vs -59.85.
