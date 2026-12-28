# Miniature camera lens, 6 elements, 4.3 mm, f/1.85

- lens: US10156702B2/embodiment-6
- source: US10156702B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 1.85
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, imaging
apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is
4.3 mm at f/1.85, with a half field of 36.7 degrees.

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
- Half field: 36.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.448 | air | stop |
| 2 | 1.698 | 0.579 | 1.545 / 56 | element 1, asphere |
| 3 | 8.153 | 0.063 | air | asphere |
| 4 | 4.832 | 0.23 | 1.65 / 21.5 | element 2, asphere |
| 5 | 1.879 | 0.2 | air | asphere |
| 6 | 2.578 | 0.53 | 1.56 / 40 | element 3, asphere |
| 7 | 6.51 | 0.33 | air | asphere |
| 8 | 4.763 | 0.335 | 1.56 / 40 | element 4, asphere |
| 9 | 7.376 | 0.378 | air | asphere |
| 10 | 10.257 | 0.343 | 1.56 / 40 | element 5, asphere |
| 11 | 3.498 | 0.185 | air | asphere |
| 12 | 1.886 | 0.764 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.63 | 0.35 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.495 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.66009 | 1.8376E-02 | 3.3538E-03 | 8.3711E-03 | -1.7284E-02 | 1.2674E-02 | -3.8155E-03 | 0 |
| 3 | 15.277 | 3.2332E-02 | 1.0295E-02 | -1.2153E-01 | 1.1886E-01 | -3.8594E-02 | 1.7767E-03 | 0 |
| 4 | 8.9083 | -6.2924E-02 | 1.405E-01 | -3.2148E-01 | 3.2587E-01 | -1.4393E-01 | 2.2452E-02 | 0 |
| 5 | -2.4975 | -6.983E-02 | 2.1567E-01 | -3.7359E-01 | 4.1594E-01 | -2.3224E-01 | 5.3259E-02 | 0 |
| 6 | 3.1722 | -7.6473E-02 | 2.3615E-02 | 8.2828E-02 | -3.6595E-01 | 5.1351E-01 | -3.4086E-01 | 8.5951E-02 |
| 7 | -65.432 | -2.0458E-02 | -6.362E-02 | 1.987E-01 | -3.9563E-01 | 3.9856E-01 | -2.1705E-01 | 4.8257E-02 |
| 8 | -1 | -3.3262E-02 | -2.8576E-01 | 6.5486E-01 | -9.091E-01 | 7.1394E-01 | -3.0315E-01 | 5.1318E-02 |
| 9 | -1 | 5.9749E-03 | -2.6125E-01 | 3.7205E-01 | -3.0781E-01 | 1.3711E-01 | -2.3525E-02 | 0 |
| 10 | 38.766 | 9.1298E-02 | -2.591E-01 | 2.5964E-01 | -2.1772E-01 | 9.5361E-02 | -1.7058E-02 | 7.6466E-04 |
| 11 | -7.2388 | -1.4222E-01 | 2.0253E-01 | -1.9798E-01 | 1.0077E-01 | -2.731E-02 | 3.7975E-03 | -2.1481E-04 |
| 12 | -7.0031 | -3.132E-01 | 1.9835E-01 | -7.8952E-02 | 2.2854E-02 | -4.4473E-03 | 4.9749E-04 | -2.3684E-05 |
| 13 | -4.4173 | -1.522E-01 | 8.0635E-02 | -3.3288E-02 | 8.9571E-03 | -1.4505E-03 | 1.2531E-04 | -4.3253E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.82 | mm | 0.0306 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.88 | mm | 0.039 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.27 | mm | 0.0582 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 22.95 | mm | 0.184 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.65 | mm | 0.0772 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 445.79 | mm | 3.57 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated 428.717): very weak element; 3-decimal rounding of
  radii and thickness spans f = 389 to 478.
