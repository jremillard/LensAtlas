# Wide-angle lens, 6 elements, 1.928 mm, f/2

- lens: US9897782B1/embodiment-2
- source: US9897782B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.928
- f_number: 2
- half_field_deg: 51.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Six-piece optical lens system with
a wide field of view". It has 6 elements and 12 aspheric surfaces. The focal length is 1.928 mm at
f/2, with a half field of 51.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 3.568 | 0.983 | 1.535 / 56 | element 1, asphere |
| 3 | 1.132 | 1.434 | air | asphere |
| 4 | 12.058 | 1.409 | 1.635 / 23.9 | element 2, asphere |
| 5 | -22.558 | 0.24 | air | asphere |
| 6 | infinity | 0.049 | air | stop |
| 7 | 2.005 | 0.957 | 1.535 / 56 | element 3, asphere |
| 8 | -1.724 | 0.048 | air | asphere |
| 9 | -8.844 | 0.49 | 1.635 / 23.9 | element 4, asphere |
| 10 | 1.723 | 0.105 | air | asphere |
| 11 | 3.217 | 1.236 | 1.535 / 56 | element 5, asphere |
| 12 | -1.804 | 0.138 | air | asphere |
| 13 | 6.8 | 0.921 | 1.635 / 23.9 | element 6, asphere |
| 14 | 1.786 | 0.645 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.167 |  |
| 16 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -4.0623 | 2.5439E-03 | 2.8125E-04 | -1.8449E-06 | -4.4109E-07 |
| 3 | -0.80139 | 5.3151E-03 | 6.4455E-03 | 6.1803E-04 | 2.5085E-04 |
| 4 | -100.15 | -2.4552E-02 | -9.2819E-03 | 4.8989E-03 | -4.5972E-04 |
| 5 | 265.9 | -8.2677E-02 | 5.132E-02 | -9.4382E-03 | 7.7741E-04 |
| 7 | -5.7989 | -1.0647E-02 | 1.4142E-02 | -4.9346E-02 | 4.8541E-03 |
| 8 | 0.45497 | 5.1408E-02 | -6.5644E-02 | 1.4055E-02 | 1.4406E-03 |
| 9 | 57.1 | -1.1581E-01 | 9.5436E-02 | -1.0448E-01 | 5.9154E-02 |
| 10 | -9.4631 | 2.0528E-02 | 5.6325E-03 | -1.7329E-03 | 3.5443E-04 |
| 11 | -0.59344 | -6.303E-03 | 1.0963E-02 | -2.4302E-03 | 6.4237E-04 |
| 12 | -2.9769 | 1.395E-02 | -4.4542E-04 | -8.2348E-03 | 4.1158E-03 |
| 13 | -101.45 | -4.4379E-02 | -1.6166E-02 | 3.6676E-03 | -1.5911E-03 |
| 14 | -6.8808 | -4.1112E-02 | 4.9707E-03 | -8.2197E-04 | 4.0465E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.928 | mm | 0.00771 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.595 | mm | 0.0288 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.454 | mm | 0.0996 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.896 | mm | 0.0152 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.209 | mm | 0.0177 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.354 | mm | 0.0188 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.069 | mm | 0.0326 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated 12.5732), `f_element4` (calculated -2.23078),
  `f_element6` (calculated -4.10748): patent's element focal lengths follow from an index of about
  1.641, not the printed d-line 1.635 (~1% off).
