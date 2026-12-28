# Camera lens, 6 elements, 3.36 mm, f/2

- lens: US8345358B2/embodiment-5
- source: US8345358B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- f_number: 2
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Largen Precision Co., Ltd. from the patent "Image-capturing optical lens assembly".
It has 6 elements and 6 aspheric surfaces. The focal length is 3.36 mm at f/2, with a half field of
40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.5532 | 0.8 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.51843 | 3.007 | air | asphere |
| 3 | 2.87522 | 1.346 | 1.53 / 55.8 | element 2, asphere |
| 4 | 42.9185 | 0.218 | air | asphere |
| 5 | infinity | 1.466 | air | stop |
| 6 | 4.252 | 1.751 | 1.755 / 52.3 | element 3 |
| 7 | -3.509 | 0.01 | 1.514 / 38.8 | element 4 |
| 8 | -3.509 | 0.3 | 1.847 / 23.8 | element 5 |
| 9 | 15.846 | 0.744 | air |  |
| 10 | 9.2601 | 1.2 | 1.53 / 55.8 | element 6, asphere |
| 11 | -26.8168 | 1 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 1.363 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.759131 | -3.64147E-03 | -6.26993E-05 | 1.82703E-06 | -2.49451E-07 |
| 2 | -1.06188 | 1.72315E-02 | -5.42813E-04 | 4.71397E-04 | -8.03152E-05 |
| 3 | 1.02585 | -2.45784E-03 | 9.49002E-04 | -3.45011E-04 | 6.80114E-05 |
| 4 | -1 | 5.62837E-03 | 6.4015E-03 | -2.92462E-03 | 1.16018E-03 |
| 10 | -9.89213 | -2.63212E-02 | 2.20131E-03 | -2.15527E-03 | 3.08103E-04 |
| 11 | -1 | -8.95045E-03 | -8.75349E-04 | -1.08664E-04 | 3.49265E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.36 | mm | 0.0134 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.23 | mm | 0.0338 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.75 | mm | 0.046 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.82 | mm | 0.0226 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.37 | mm | 0.027 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.14 | mm | 0.105 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
