# Miniature camera lens, 4 elements, 3.33 mm, f/2.8

- lens: US9753247B2/embodiment-2
- source: US9753247B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.33
- f_number: 2.8
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system,
image capturing device, and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.33 mm at f/2.8, with a half field of 34.7 degrees.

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
- Half field: 34.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.035 | air | stop |
| 2 | 2.391 | 0.445 | 1.544 / 55.9 | element 1, asphere |
| 3 | -3.826 | 0.761 | air | asphere |
| 4 | -0.578 | 0.3 | 1.65 / 21.4 | element 2, asphere |
| 5 | -1.023 | 0.085 | air | asphere |
| 6 | 1.419 | 0.64 | 1.544 / 55.9 | element 3, asphere |
| 7 | 19.876 | 0.39 | air | asphere |
| 8 | -22.842 | 0.825 | 1.544 / 55.9 | element 4, asphere |
| 9 | 4.557 | 0.45 | air | asphere |
| 10 | infinity | 0.353 | 1.517 / 64.2 |  |
| 11 | infinity | 0.187 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.831 | -9.1958E-02 | -2.0736E-01 | 4.8865E-02 | -5.7691E-01 | 0 | 0 | 0 |
| 3 | 13.452 | -1.802E-01 | -1.2392E-01 | 5.44E-02 | -2.0307E-01 | 0 | 0 | 0 |
| 4 | -2.6999 | -3.934E-01 | 4.9432E-01 | 1.8765E+00 | -1.8298E+00 | -4.9749E+00 | 9.3283E+00 | -4.3958E+00 |
| 5 | -1.1705 | 1.6465E-02 | 2.3061E-01 | 2.4603E-01 | 6.8464E-02 | -2.6405E-01 | -2.5309E-01 | 2.7421E-01 |
| 6 | -13.342 | 1.8317E-02 | 2.5586E-03 | -1.7708E-03 | -5.0861E-04 | 1.8126E-04 | 1.0953E-04 | -4.055E-05 |
| 7 | 0.96989 | 2.6548E-02 | 4.0862E-03 | -6.9743E-04 | -1.7939E-04 | -3.7024E-05 | -8.3441E-06 | 3.7835E-06 |
| 8 | 47.572 | -2.427E-02 | 1.1716E-02 | 8.4828E-04 | -1.8034E-04 | -8.2874E-05 | -1.4313E-05 | 4.92E-06 |
| 9 | 0.51892 | -5.5907E-02 | 1.1338E-03 | 1.2024E-03 | -2.6761E-04 | 2.5611E-06 | 1.1215E-05 | -1.9098E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.77 | mm | 0.0222 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.78 | mm | 0.0222 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.91 | mm | 0.0553 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
