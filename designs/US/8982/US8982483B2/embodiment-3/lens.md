# Miniature camera lens, 4 elements, 4.41 mm, f/2.72

- lens: US8982483B2/embodiment-3
- source: US8982483B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.41
- f_number: 2.72
- half_field_deg: 32.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.41 mm at f/2.72, with a
half field of 32.1 degrees.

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
- Half field: 32.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.64471 | 0.66 | 1.544 / 55.9 | element 1, asphere |
| 2 | 13.4771 | 0.03 | air | asphere |
| 3 | infinity | 0.183 | air | stop |
| 4 | -3.0142 | 0.362 | 1.633 / 23.4 | element 2, asphere |
| 5 | -9.2593 | 1.047 | air | asphere |
| 6 | 12.2549 | 0.755 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.32252 | 0.783 | air | asphere |
| 8 | -0.51191 | 0.35 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.77151 | 0.3 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.487 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.416658 | 3.24472E-02 | -2.8345E-02 | 4.22812E-02 | 3.66356E-02 | -5.2792E-02 |
| 2 | -13.2537 | -1.09285E-02 | -6.76472E-02 | 1.1531E-01 | -1.33886E-01 | -1.41611E-03 |
| 4 | 11.5755 | 1.4581E-02 | 1.70327E-01 | -3.26067E-01 | 3.56218E-01 | -5.18087E-04 |
| 5 | 34.6475 | 4.12377E-02 | 2.3088E-02 | 8.42943E-03 | -5.99071E-03 | 7.68091E-03 |
| 6 | 6.02055 | -5.9723E-02 | -3.27261E-03 | -4.69127E-03 | 2.73767E-04 | -7.50415E-04 |
| 7 | 0.95715 | -5.51631E-02 | -1.06461E-02 | 2.10422E-02 | -5.48755E-03 | 1.35302E-03 |
| 8 | -1.45772 | 2.05557E-02 | 1.49015E-02 | 3.54236E-03 | -2.26692E-03 | 2.38317E-04 |
| 9 | -2.0177 | 1.21808E-01 | -3.04517E-02 | 6.93535E-04 | 4.70054E-04 | -3.97141E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.41 | mm | 0.0176 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.22 | mm | 0.0578 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.65 | mm | 0.0292 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.39 | mm | 0.0431 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
