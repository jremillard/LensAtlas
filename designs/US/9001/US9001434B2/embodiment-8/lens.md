# Miniature camera lens, 6 elements, 9.41 mm, f/2.8

- lens: US9001434B2/embodiment-8
- source: US9001434B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.41
- f_number: 2.8
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system and image
capturing device". It has 6 elements and 12 aspheric surfaces. The focal length is 9.41 mm at f/2.8,
with a half field of 39.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.646 | 1.529 | 1.587 / 59.5 | element 1, asphere |
| 2 | 24.048 | 0.059 | air | asphere |
| 3 | infinity | 0.857 | air | stop |
| 4 | 10.778 | 0.4 | 1.64 / 23.3 | element 2, asphere |
| 5 | 6.006 | 0.343 | air | asphere |
| 6 | 18.735 | 1.866 | 1.535 / 55.7 | element 3, asphere |
| 7 | -5.903 | 0.656 | air | asphere |
| 8 | -1.693 | 0.79 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.652 | 0.156 | air | asphere |
| 10 | 4.603 | 1.578 | 1.535 / 55.7 | element 5, asphere |
| 11 | infinity | 0.892 | air | asphere |
| 12 | -13.87 | 2.374 | 1.544 / 55.9 | element 6, asphere |
| 13 | 8.12 | 0.8 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.32504 | 6.8875E-06 | -1.6378E-05 | -4.8234E-06 | -1.4269E-06 | 0 | 0 | 0 |
| 2 | -41.514 | -1.2393E-03 | 9.7646E-05 | -2.3094E-04 | 8.1444E-05 | -1.1517E-05 | 0 | 0 |
| 4 | -42.05 | -6.6525E-03 | 4.4418E-04 | -1.7586E-04 | 3.113E-05 | -4.0952E-06 | 1.3872E-07 | 0 |
| 5 | 1.8936 | -1.1454E-02 | 1.3832E-03 | -2.5432E-04 | 3.6251E-05 | -3.1142E-06 | 1.1253E-07 | 0 |
| 6 | 4.9145 | -3.1021E-03 | 1.416E-04 | -2.0643E-05 | -2.8915E-06 | 6.4568E-07 | -2.038E-08 | 0 |
| 7 | 1.0595 | -1.7683E-03 | 4.7616E-05 | -8.0984E-05 | 1.9314E-05 | -1.929E-06 | 7.0945E-08 | 0 |
| 8 | -2.743 | -5.5142E-03 | 1.7432E-04 | 1.3124E-05 | 3.6809E-06 | -2.4174E-08 | -1.2473E-08 | 0 |
| 9 | -3.244 | -3.2984E-03 | -3.9394E-05 | 1.2973E-05 | 3.3667E-07 | 1.3619E-08 | 3.6148E-10 | 0 |
| 10 | -10.568 | -3.4041E-03 | 8.582E-04 | -1.5643E-04 | 1.6028E-05 | -1.1521E-06 | 4.6596E-08 | -7.4977E-10 |
| 11 | 0 | -1.9452E-03 | 3.8637E-04 | -1.873E-05 | -2.0185E-06 | 2.0925E-07 | -6.5682E-09 | 7.0195E-11 |
| 12 | 2.7389 | -3.3709E-03 | -1.2791E-04 | 3.8014E-05 | -2.1446E-06 | 5.7844E-08 | -7.782E-10 | 3.9913E-12 |
| 13 | -0.18093 | -2.9508E-03 | 1.595E-05 | 2.4193E-06 | -1.0574E-07 | 1.9207E-09 | -1.7491E-11 | 6.0921E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.41 | mm | 0.0376 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.19 | mm | 0.0975 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -21.92 | mm | 0.175 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.62 | mm | 0.069 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.79 | mm | 0.0863 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.6 | mm | 0.0688 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.07 | mm | 0.0726 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
