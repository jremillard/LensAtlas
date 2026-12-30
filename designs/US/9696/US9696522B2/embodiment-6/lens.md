# Wide-angle lens, 5 elements, 1.11 mm, f/2.6

- lens: US9696522B2/embodiment-6
- source: US9696522B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.11
- f_number: 2.6
- half_field_deg: 69
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 1.11 mm at f/2.6, with a half field of 69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.171 | 1 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.882 | 1.799 | air | asphere |
| 3 | 71.873 | 0.75 | 1.544 / 55.9 | element 2, asphere |
| 4 | 2.519 | 0.34 | air | asphere |
| 5 | 2.655 | 2.053 | 1.639 / 23.5 | element 3, asphere |
| 6 | infinity | 1.604 | air | asphere |
| 7 | infinity | 0.394 | air | stop |
| 8 | 2.034 | 1.491 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.626 | 0.07 | air | asphere |
| 10 | -0.602 | 2.099 | 1.639 / 23.5 | element 5, asphere |
| 11 | -1.636 | 0.2 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 1 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -8.2535 | 7.8093E-03 | -5.4449E-04 | 2.1659E-05 | -5.179E-07 | 7.1042E-09 | -4.3031E-11 |
| 2 | 0.90671 | 1.9433E-02 | -2.0406E-03 | 1.2942E-03 | -1.0085E-04 | 1.6085E-08 | -7.0171E-18 |
| 3 | 99 | 2.1788E-02 | -3.4258E-03 | 5.6928E-04 | -1.0204E-04 | 3.1202E-06 | -1.1498E-07 |
| 4 | 0.28357 | 3.2803E-02 | -9.681E-03 | -2.4689E-04 | -1.811E-04 | 2.7672E-06 | 2.4571E-07 |
| 5 | 0.0041445 | 2.2499E-03 | -1.6875E-03 | -6.314E-04 | -6.8121E-05 | 8.1337E-16 | -2.4579E-18 |
| 6 | 0 | -9.9334E-04 | -3.3648E-03 | -7.6851E-04 | 4.2297E-04 | -3.0217E-16 | -6.7564E-18 |
| 8 | 1.3701 | -5.3855E-02 | 5.3107E-02 | -2.0335E-01 | 2.9135E-01 | -1.8291E-01 | 3.8463E-02 |
| 9 | -1.0401 | 7.8459E-01 | -9.164E-01 | 5.0887E-01 | -2.0484E-01 | 1.2569E-01 | -4.0272E-02 |
| 10 | -1.78 | 4.0965E-01 | -5.977E-01 | 2.4072E-01 | 2.8318E-02 | -2.3096E-02 | 0 |
| 11 | -1.0931 | 5.0655E-02 | 1.5957E-02 | -1.4433E-02 | 5.2743E-03 | -6.9639E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.11 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.38 | mm | 0.027 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.82 | mm | 0.0386 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.16 | mm | 0.0333 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.1 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.17 | mm | 0.0574 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14 of surfaces 8, 9, 10 are
  placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
