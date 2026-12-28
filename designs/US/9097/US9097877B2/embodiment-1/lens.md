# Miniature camera lens, 5 elements, 2.73 mm, f/2.25

- lens: US9097877B2/embodiment-1
- source: US9097877B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.73
- f_number: 2.25
- half_field_deg: 42.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 5 elements and 10 aspheric surfaces. The focal length is 2.73 mm at
f/2.25, with a half field of 42.6 degrees.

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
- Half field: 42.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.568 | 0.298 | 1.572 / 55 | element 1, asphere |
| 2 | 9.076 | -0.021 | air | asphere |
| 3 | infinity | 0.184 | air | stop |
| 4 | 2.56 | 0.611 | 1.544 / 55.9 | element 2, asphere |
| 5 | -10 | 0.323 | air | asphere |
| 6 | -1.273 | 0.55 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.998 | 0.035 | air | asphere |
| 8 | 27.947 | 0.3 | 1.65 / 21.4 | element 4, asphere |
| 9 | 2.962 | 0.05 | air | asphere |
| 10 | 1.256 | 0.667 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.167 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.308 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -38.307 | -8.1595E-02 | -1.0128E-01 | 2.2728E-01 | -1.1272E+00 | 5.1239E-01 | 2.2729E+00 | -3.2354E+00 |
| 2 | 1 | -3.3171E-01 | 1.1147E-03 | -5.3702E-01 | 1.8155E+00 | -3.9189E+00 | 2.6728E+00 | 1.1871E+00 |
| 4 | -3.3573 | -2.4973E-01 | -2.5265E-01 | 3.6524E-02 | -8.9325E-01 | 1.0872E+00 | -2.5272E+00 | 1.963E+00 |
| 5 | -30 | -1.9603E-02 | -2.909E-01 | -6.1478E-02 | 4.7196E-02 | 1.0681E-01 | -1.0253E-01 | -1.3549E-02 |
| 6 | -6.3873 | 1.9484E-02 | -8.3843E-02 | -1.717E-01 | 1.4355E-01 | 9.6947E-02 | 5.0394E-02 | -7.8123E-02 |
| 7 | -0.63562 | -1.2448E-01 | 1.1929E-01 | -1.2193E-02 | -8.7244E-03 | -7.508E-03 | -3.9236E-03 | 4.1302E-02 |
| 8 | -1 | -4.9237E-01 | -6.5247E-02 | 1.5343E-01 | 7.4669E-02 | -5.15E-03 | -2.2189E-02 | 5.481E-04 |
| 9 | -10 | -4.0693E-01 | 1.4512E-01 | -2.7487E-03 | 1.9818E-02 | 3.9251E-03 | -5.9128E-03 | 3.3487E-04 |
| 10 | -8.981 | -3.883E-02 | -1.0491E-01 | 9.6144E-02 | -3.5469E-02 | 4.8401E-03 | 0 | 0 |
| 11 | -4.806 | -4.3764E-02 | -2.5254E-03 | 3.272E-03 | -8.6888E-04 | 5.4158E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.73 | mm | 0.0109 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.7 | mm | 0.126 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.81 | mm | 0.0305 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.97 | mm | 0.0398 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.12 | mm | 0.041 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 19.08 | mm | 0.153 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
