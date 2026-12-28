# Miniature camera lens, 3 elements, 1.037 mm, f/2.005

- lens: US12736787B2/embodiment-2
- source: US12736787B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.037
- f_number: 2.005
- half_field_deg: 40.68
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 1.037 mm at
f/2, with a half field of 40.68 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.68 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.032 | air | stop |
| 2 | 0.75145285 | 0.234 | 1.544 / 55.9604 | element 1, asphere |
| 3 | -4.84620455 | 0.127 | air | asphere |
| 4 | -0.48632932 | 0.272 | 1.544 / 55.9604 | element 2, asphere |
| 5 | -0.62939258 | 0.025 | air | asphere |
| 6 | 0.40972703 | 0.15 | 1.6613 / 20.3729 | element 3, asphere |
| 7 | 0.43214745 | 0.694 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -10.8824 | 1.544355E+00 | 1.111396E+02 | -8.657218E+03 | 2.664285E+05 | -2.113056E+06 | -9.332098E+07 | 2.856171E+09 |
| 3 | 272.2223 | -2.916006E+00 | 2.126933E+02 | -1.572666E+04 | 6.880928E+05 | -1.922589E+07 | 3.426172E+08 | -3.736413E+09 |
| 4 | -14.27661 | -1.346509E+01 | 1.800939E+02 | 4.306189E+02 | -1.981507E+05 | 7.675816E+06 | -1.547818E+08 | 1.800148E+09 |
| 5 | -2.770845 | -2.978364E+01 | 1.056582E+03 | -2.719373E+04 | 4.884297E+05 | -6.013333E+06 | 4.938007E+07 | -2.567866E+08 |
| 6 | -21.2387 | -1.669836E+00 | -1.104054E+02 | 4.648233E+03 | -1.069069E+05 | 1.498021E+06 | -1.30684E+07 | 6.903518E+07 |
| 7 | -3.19669 | -7.128461E+00 | 5.956791E+01 | -3.968012E+02 | 1.650206E+03 | -2.141208E+03 | -2.045229E+04 | 1.345699E+05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -3.13885E+10 | 1.263957E+11 |
| 3 | 2.256512E+10 | -5.722554E+10 |
| 4 | -1.135845E+10 | 3.013419E+10 |
| 5 | 7.611092E+08 | -9.744764E+08 |
| 6 | -2.018127E+08 | 2.499173E+08 |
| 7 | -3.402561E+05 | 3.261618E+05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.037 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.2099 | mm | 0.00968 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.01 | mm | 0.0961 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.2191 | mm | 0.0258 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.68 deg | 0.93 | mm | 0.0186 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element2` (calculated -11.9136): meniscus with R=-0.4863/-0.6294, d=0.272,
  n=1.544 gives -11.91, printed -12.01 (sensitive thick meniscus).
- **Doubtful value** `f_element3` (calculated 3.26008): printed focal length of this high-dispersion
  element fits the design wavelength (about 555 nm), not the d line.
- **Doubtful value** `ih` (calculated 0.981514): the printed height may be that of the image sensor,
  or a rounded field angle.
