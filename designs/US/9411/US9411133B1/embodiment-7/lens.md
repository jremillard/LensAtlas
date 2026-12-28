# Miniature camera lens, 5 elements, 8.51 mm, f/2.7

- lens: US9411133B1/embodiment-7
- source: US9411133B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.51
- f_number: 2.7
- half_field_deg: 19.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 8.51 mm at f/2.7, with a half field of 19.5 degrees.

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
- Half field: 19.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.63 | air | stop |
| 2 | 2.109 | 0.996 | 1.54 / 59.7 | element 1, asphere |
| 3 | -103.049 | 0.071 | air | asphere |
| 4 | 5.821 | 0.513 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.086 | 0.492 | air | asphere |
| 6 | 5.986 | 0.301 | 1.53 / 55.8 | element 3, asphere |
| 7 | 5.932 | 1.687 | air | asphere |
| 8 | -3.393 | 0.414 | 1.64 / 23.3 | element 4, asphere |
| 9 | -6.859 | 0.32 | air | asphere |
| 10 | 1.628 | 0.457 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.594 | 0.98 | air | asphere |
| 12 | infinity | 0.42 | 1.517 / 64.2 |  |
| 13 | infinity | 1.188 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.034144 | -5.388E-03 | 8.8986E-03 | -4.2494E-03 | -1.9306E-03 | 2.085E-03 | -4.6613E-04 | 0 |
| 3 | -43.275 | -1.6981E-02 | 2.7806E-02 | -7.9366E-03 | -1.0533E-03 | 1.0057E-03 | -2.2688E-04 | 0 |
| 4 | -60.449 | -4.2064E-02 | 3.9066E-02 | 3.6437E-03 | -1.2032E-02 | 4.8922E-03 | -6.9478E-04 | 0 |
| 5 | -6.2195 | -3.8937E-02 | 4.2143E-02 | -2.2376E-02 | 2.8573E-02 | -1.5207E-02 | 3.8011E-03 | 0 |
| 6 | 7.8926 | -1.2756E-01 | 1.0593E-01 | -1.6945E-01 | 2.3771E-01 | -1.6244E-01 | 5.3586E-02 | -7.0337E-03 |
| 7 | 16.31 | -4.8105E-02 | 3.8256E-02 | -1.4672E-02 | 2.8493E-02 | -1.601E-02 | 2.0586E-03 | 0 |
| 8 | -90 | -3.8958E-02 | 2.6473E-02 | -6.9046E-03 | 1.7517E-03 | -6.1827E-04 | 1.2833E-04 | -9.5735E-06 |
| 9 | 1.8497 | 5.1462E-03 | -2.7854E-02 | 2.6987E-02 | -9.7577E-03 | 1.7171E-03 | -1.4637E-04 | 4.879E-06 |
| 10 | -14.689 | -1.294E-01 | 1.8326E-02 | 3.8856E-03 | -1.1885E-03 | 1.1511E-04 | -4.5274E-06 | 7.1598E-08 |
| 11 | -13.814 | -1.0435E-01 | 2.9377E-02 | -6.049E-03 | 9.5392E-04 | -1.086E-04 | 1.0394E-05 | -5.1082E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.51 | mm | 0.034 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.84 | mm | 0.0307 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.37 | mm | 0.043 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1357.35 | mm | 10.9 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.01 | mm | 0.0881 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 38.81 | mm | 0.31 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated 1332.82): nearly powerless element; printed 1357.35,
  the table gives 1332.8.
