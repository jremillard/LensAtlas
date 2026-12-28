# Miniature camera lens, 5 elements, 4.12 mm, f/2.72

- lens: US8339718B1/embodiment-4
- source: US8339718B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.12
- f_number: 2.72
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.12 mm at f/2.72, with a
half field of 34.6 degrees.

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
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.87246 | 0.533 | 1.544 / 55.9 | element 1, asphere |
| 2 | -8.8172 | 0.002 | air | asphere |
| 3 | infinity | 0.091 | air | stop |
| 4 | -6.086 | 0.264 | 1.64 / 23.3 | element 2, asphere |
| 5 | 71.4286 | 0.673 | air | asphere |
| 6 | -3.7449 | 0.368 | 1.64 / 23.3 | element 3, asphere |
| 7 | 52.6316 | 0.243 | air | asphere |
| 8 | 3.9405 | 1.087 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.04165 | 0.275 | air | asphere |
| 10 | -0.96436 | 0.345 | 1.544 / 55.9 | element 5, asphere |
| 11 | 8.5179 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.333 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.33718 | 4.0169E-03 | 5.19565E-03 | -5.20229E-02 | 4.52589E-02 | -3.36566E-02 | 5.15176E-03 | 0 |
| 2 | -1 | -4.385E-02 | 6.97735E-02 | -6.80629E-02 | -5.34099E-02 | 1.18791E-01 | -5.35846E-02 | 0 |
| 4 | -4.4304 | -3.07207E-02 | 1.71776E-01 | -2.80765E-01 | 2.112E-01 | -1.07113E-01 | 8.38942E-02 | 0 |
| 5 | -1 | -3.34876E-02 | 4.85494E-02 | -9.24214E-02 | -1.36316E-02 | 3.27215E-02 | 4.06114E-03 | 0 |
| 6 | -10 | -2.81798E-01 | 1.0328E-01 | -9.65794E-02 | 7.41622E-02 | -2.50721E-02 | 5.01604E-04 | 0 |
| 7 | -1 | -2.954E-01 | 2.0915E-01 | -1.20586E-01 | 6.21327E-02 | -4.88612E-03 | -2.40111E-03 | 0 |
| 8 | -1 | -1.76705E-01 | 7.8497E-02 | 8.55008E-03 | -1.94101E-02 | 6.47621E-03 | -7.58818E-04 | 0 |
| 9 | -0.775792 | 1.16815E-01 | -3.64736E-02 | 3.45758E-02 | -1.11108E-02 | 1.22317E-03 | -3.81004E-06 | 0 |
| 10 | -1.42147 | 1.06022E-01 | -4.01396E-02 | 8.24537E-03 | -6.10398E-04 | 4.36161E-05 | -3.1554E-06 | -8.16383E-07 |
| 11 | -1 | -1.12677E-02 | -6.8648E-03 | 1.43651E-03 | -3.19004E-05 | -2.09879E-05 | -7.67466E-07 | 4.19184E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.12 | mm | 0.0165 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.89 | mm | 0.0231 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.75 | mm | 0.07 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.45 | mm | 0.0436 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.64 | mm | 0.0131 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.57 | mm | 0.0126 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
