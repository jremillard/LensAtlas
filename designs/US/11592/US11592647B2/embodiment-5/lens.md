# Miniature camera lens, 5 elements, 3.5 mm, f/1.4

- lens: US11592647B2/embodiment-5
- source: US11592647B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.5
- f_number: 1.4
- half_field_deg: 40.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.5 mm at f/1.4, with a half field
of 40.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 450 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.4971 | 0.4666 | 1.62 / 23.5 | element 1, asphere |
| 2 | 3.8105 | 0.1384 | air | asphere |
| 3 | infinity | 0.269 | air | stop in the patent, stop |
| 4 | 70.4148 | 0.4926 | 1.64 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 9.9628 | 0.1535 | air | 4 in the patent, asphere |
| 6 | 1.528 | 0.5131 | 1.62 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 2.45 | 0.6815 | air | 6 in the patent, asphere |
| 8 | -2.3398 | 0.8568 | 1.64 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | -1.2683 | 0.03 | air | 8 in the patent, asphere |
| 10 | 2.0961 | 0.6291 | 1.62 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | 1.0693 | 0.7815 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.358 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.5445 | 4.5178E-02 | -1.632E-02 | -3.326E-02 | 9.0874E-02 | -1.2655E-01 | 1.0041E-01 | -4.599E-02 |
| 2 | -11.8685 | 8.28E-03 | -5.557E-02 | 1.9102E-01 | -4.5577E-01 | 6.3376E-01 | -5.4388E-01 | 2.8293E-01 |
| 4 | -40.6302 | -7.635E-02 | 1.0963E-01 | -3.0231E-01 | 5.4168E-01 | -6.623E-01 | 5.2631E-01 | -2.5937E-01 |
| 5 | -99 | -2.9219E-01 | 3.576E-01 | -4.9517E-01 | 5.8411E-01 | -5.2327E-01 | 3.2637E-01 | -1.3154E-01 |
| 6 | -0.143 | -2.4186E-01 | 1.9646E-01 | -3.1064E-01 | 3.3219E-01 | -2.3595E-01 | 1.0783E-01 | -3.107E-02 |
| 7 | -1.9905 | 7.4792E-02 | -1.1772E-01 | 5.0245E-02 | 1.1207E-02 | -2.028E-02 | 7.621E-03 | -7.6E-04 |
| 8 | -1.8901 | 6.7433E-02 | -6.546E-02 | 7.1394E-02 | -7.324E-02 | 6.1037E-02 | -3.009E-02 | 7.934E-03 |
| 9 | -1.0718 | 1.2846E-01 | -1.7891E-01 | 2.2367E-01 | -2.1253E-01 | 1.3911E-01 | -5.965E-02 | 1.6134E-02 |
| 10 | -1.6892 | -9.932E-02 | 4.7122E-02 | -2.838E-02 | 1.4388E-02 | -4.9E-03 | 1.071E-03 | -1.4E-04 |
| 11 | -4.5445 | -2.923E-02 | 1.1051E-02 | -7.58E-03 | 3.858E-03 | -1.21E-03 | 2.31E-04 | -2.7E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1.1181E-02 | -1.1E-03 |
| 2 | -8.18E-02 | 1.012E-02 |
| 4 | 7.2026E-02 | -8.61E-03 |
| 5 | 3.0571E-02 | -3.11E-03 |
| 6 | 5.302E-03 | -4.3E-04 |
| 7 | -1.8E-04 | 3.49E-05 |
| 8 | -9.9E-04 | 3.89E-05 |
| 9 | -2.49E-03 | 1.65E-04 |
| 10 | 1.09E-05 | -3.5E-07 |
| 11 | 1.69E-06 | -4.6E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.34 | mm | 0.0827 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -18.33 | mm | 0.147 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.43 | mm | 0.0434 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.33 | mm | 0.0266 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.62 | mm | 0.037 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.9 deg | 2.95 | mm | 0.059 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, object distance.
- **Doubtful value** `f_element4` (calculated 3.29821): 3.33 vs 3.298, about 1%; printed indices are
  rounded to two decimals.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
