# Wide-angle lens, 6 elements, 2.21 mm, f/2

- lens: US9176300B2/embodiment-4
- source: US9176300B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.21
- f_number: 2
- half_field_deg: 59.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
device and vehicle photographing device". It has 6 elements and 8 aspheric surfaces. The focal
length is 2.21 mm at f/2, with a half field of 59.9 degrees.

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
- Half field: 59.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.687 | 0.5 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.071 | 2.642 | air | asphere |
| 3 | -4.328 | 2.007 | 1.64 / 23.3 | element 2, asphere |
| 4 | -3.538 | 0.05 | air | asphere |
| 5 | infinity | 0.412 | air | stop |
| 6 | 5.502 | 1.367 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.61 | 0.636 | air | asphere |
| 8 | -6.01 | 0.5 | 1.847 / 23.8 | element 4 |
| 9 | 2.857 | 0.005 | air |  |
| 10 | 2.857 | 2.008 | 1.804 / 46.5 | element 5 |
| 11 | -4.93 | 0.183 | air |  |
| 12 | 4.147 | 0.4 | 1.64 / 23.3 | element 6, asphere |
| 13 | 2.618 | 0.891 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 1.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 2.819 | 7.5808E-04 | -1.7015E-05 | -2.9863E-07 | 8.0532E-08 | 0 | 0 |
| 2 | -0.6027 | 4.5143E-03 | -2.4722E-04 | 3.6553E-04 | -5.1778E-05 | 0 | 0 |
| 3 | 1.7216 | -7.9103E-03 | 4.2553E-04 | 6.0294E-04 | -2.3619E-05 | 0 | 0 |
| 4 | -4.433 | 2.0262E-03 | 1.5884E-03 | 1.4384E-04 | 4.1808E-04 | 0 | 0 |
| 6 | 1.4407 | 5.8179E-03 | -3.0328E-03 | 5.5116E-04 | -3.0947E-05 | 0 | 0 |
| 7 | 0.016121 | 1.9017E-03 | 9.4215E-04 | -1.4296E-04 | 6.0066E-05 | 0 | 0 |
| 12 | -18.294 | -4.0077E-02 | -7.8735E-03 | 5.1277E-03 | -1.5704E-03 | 2.6745E-04 | -1.7561E-05 |
| 13 | -1.7916 | -6.119E-02 | 8.0938E-03 | 9.4435E-04 | -5.7626E-04 | 1.1174E-04 | -7.4617E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.21 | mm | 0.00884 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.44 | mm | 0.0355 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.21 | mm | 0.122 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.46 | mm | 0.0277 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.23 | mm | 0.0178 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -12.37 | mm | 0.099 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
