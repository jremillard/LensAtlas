# Wide-angle lens, 6 elements, 0.95 mm, f/2.25

- lens: US9733455B1/embodiment-2
- source: US9733455B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.95
- f_number: 2.25
- half_field_deg: 55.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly, image
capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 0.95 mm at f/2.25, with a half field of 55.9 degrees.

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
- Half field: 55.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.103 | 0.389 | 1.544 / 55.9 | element 1, asphere |
| 2 | 0.581 | 0.764 | air | asphere |
| 3 | 0.636 | 0.26 | 1.66 / 20.4 | element 2, asphere |
| 4 | 0.594 | 0.35 | air | asphere |
| 5 | infinity | 0.082 | air | stop |
| 6 | 2.875 | 0.618 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.001 | 0.1 | air | asphere |
| 8 | 1.741 | 0.23 | 1.66 / 20.4 | element 4, asphere |
| 9 | 1.064 | 0.075 | air | asphere |
| 10 | 2.629 | 1.049 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.773 | 0.05 | air | asphere |
| 12 | -2.731 | 0.307 | 1.66 / 20.4 | element 6, asphere |
| 13 | 20.976 | 0.3 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.283 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.8672 | 1.6007E-01 | -1.0465E-01 | 4.1639E-02 | -1.076E-02 | 2.7808E-03 | -5.7982E-04 | 5.4062E-05 |
| 2 | -0.83414 | -2.0898E-02 | 5.1988E-01 | -1.0078E+00 | -2.2874E-01 | 1.0726E+00 | -6.363E-01 | 1.1991E-01 |
| 3 | -0.39848 | -2.1731E-01 | 2.4462E-01 | -7.5333E-01 | -4.3216E+00 | 3.1027E+00 | 0 | 0 |
| 4 | 0.19985 | -4.5124E-01 | 3.8965E+00 | -2.2181E+01 | 6.547E+01 | 0 | 0 | 0 |
| 6 | -2.9148 | 1.0968E-01 | -4.4885E-01 | 3.1892E-01 | 5.4522E-01 | 0 | 0 | 0 |
| 7 | 0.29185 | -1.1989E+00 | 5.2796E+00 | -1.0311E+01 | 7.9534E+00 | 0 | 0 | 0 |
| 8 | 1.6414 | -2.3478E+00 | 6.3283E+00 | -8.9849E+00 | 4.9135E+00 | 0 | 0 | 0 |
| 9 | -9.9751 | -5.3745E-01 | 4.309E-01 | 1.3778E+00 | -3.0169E+00 | 2.2967E+00 | -6.0022E-01 | 0 |
| 10 | 5.7756 | -2.1354E-01 | 1.0844E+00 | -5.8604E+00 | 1.4511E+01 | -1.9086E+01 | 1.3168E+01 | -3.7894E+00 |
| 11 | -2.2789 | 2.2092E-02 | 1.7084E-01 | 3.6064E+00 | -1.2321E+01 | 1.5589E+01 | -9.1162E+00 | 2.093E+00 |
| 12 | -22.653 | -5.4554E-01 | 3.0859E+00 | -6.9265E+00 | 8.994E+00 | -7.7872E+00 | 3.8229E+00 | -7.5874E-01 |
| 13 | -1 | -2.4684E-02 | 6.0143E-01 | -1.2929E+00 | 1.1822E+00 | -5.7131E-01 | 1.4321E-01 | -1.4685E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.95 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.62 | mm | 0.013 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.42 | mm | 0.0754 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.45 | mm | 0.0116 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.79 | mm | 0.0383 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.23 | mm | 0.00984 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.64 | mm | 0.0291 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 9.3265): weak meniscus (R 0.636/0.594); table gives
  9.327, printed 9.42, within rounding of the radii.
