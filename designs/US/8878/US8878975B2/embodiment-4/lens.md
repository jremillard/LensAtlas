# Miniature camera lens, 4 elements, 3.51 mm, f/2.6

- lens: US8878975B2/embodiment-4
- source: US8878975B2
- example: Embodiment 4, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.51
- f_number: 2.6
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image optical lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.51 mm at f/2.6, with a half field
of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.30856 | 0.595 | 1.566 / 61.1 | element 1, asphere |
| 2 | -25.9105 | 0.007 | air | asphere |
| 3 | infinity | 0.035 | air | stop |
| 4 | -5.3798 | 0.273 | 1.65 / 21.4 | element 2, asphere |
| 5 | 11.96 | 0.432 | air | asphere |
| 6 | -2.34214 | 1.081 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.09718 | 0.397 | air | asphere |
| 8 | -4.4487 | 0.333 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.55872 | 0.5 | air | asphere |
| 10 | infinity | 0.11 | 1.517 / 64.2 |  |
| 11 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.618534 | 9.8412E-03 | -6.29738E-02 | 8.79599E-02 | -2.44312E-01 | 0 | 0 | 0 |
| 2 | 1 | -4.91295E-02 | -2.37947E-02 | -1.67767E-01 | 8.43736E-02 | 0 | 0 | 0 |
| 4 | -50 | 1.90546E-01 | -5.45965E-03 | -1.12587E-01 | 2.38133E-01 | 5.46028E-02 | 0 | 0 |
| 5 | 50 | 3.29033E-01 | -8.63707E-02 | 2.866E-01 | 0 | 0 | 0 | 0 |
| 6 | 3.22863 | -1.6078E-02 | -2.7788E-02 | -7.2134E-02 | -2.71415E-01 | 4.17283E-01 | -1.29146E-01 | -3.36372E-01 |
| 7 | -4.58661 | -1.47442E-01 | 1.10697E-01 | -4.06843E-02 | -1.34492E-02 | 9.75578E-03 | 1.88754E-03 | -1.65908E-03 |
| 8 | 1.59537 | -7.22113E-02 | 3.04849E-02 | -1.8333E-03 | -5.23816E-04 | -1.20641E-04 | 4.45191E-05 | -1.52191E-06 |
| 9 | -11.3562 | -7.37793E-02 | 2.9347E-02 | -8.53251E-03 | 1.31579E-03 | -2.91718E-05 | -1.88008E-05 | 1.70109E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.51 | mm | 0.014 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.22 | mm | 0.0178 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.68 | mm | 0.0454 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.9 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.08 | mm | 0.0166 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
