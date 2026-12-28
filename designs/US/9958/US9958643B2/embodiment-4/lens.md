# Miniature camera lens, 4 elements, 1.329 mm, f/2

- lens: US9958643B2/embodiment-4
- source: US9958643B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.329
- f_number: 2
- half_field_deg: 37.52
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.329 mm at
f/2, with a half field of 37.52 degrees.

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
- Half field: 37.515 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.796358327 | 0.175 | 1.584 / 29.88 | element 1, asphere |
| 2 | 0.752894203 | 0.095 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 0.69002414 | 0.289 | 1.545 / 55.96 | element 2, asphere |
| 5 | -5.470145447 | 0.127 | air | asphere |
| 6 | -0.375226684 | 0.175 | 1.642 / 22.46 | element 3, asphere |
| 7 | -0.480949837 | 0.05 | air | asphere |
| 8 | 0.634776701 | 0.175 | 1.642 / 22.46 | element 4, asphere |
| 9 | 0.628050498 | 0.13 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.13 |  |
| 11 | infinity | 0.446 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -15.5907 | 3.931058E+00 | -1.040453E+02 | 2.548788E+03 | -4.367449E+04 | 4.647813E+05 | -2.94407E+06 | 1.013712E+07 |
| 2 | -32.77696 | 6.407587E+00 | -1.208225E+02 | -4.252993E+01 | 4.938506E+04 | -1.098966E+06 | 1.140707E+07 | -5.908647E+07 |
| 4 | -0.1338964 | -7.455663E-01 | -4.905075E+01 | 2.152711E+03 | -6.180943E+04 | 9.823348E+05 | -9.044375E+06 | 4.382259E+07 |
| 5 | -26.44155 | -3.112638E-01 | -7.316173E+01 | 1.536768E+03 | -3.005936E+04 | 3.189116E+05 | -1.714189E+06 | 4.420446E+06 |
| 6 | -0.9444825 | 1.474769E+00 | -2.913984E+01 | 1.861605E+02 | -1.107176E+03 | 8.405416E+04 | -9.804138E+05 | 4.31612E+06 |
| 7 | -0.8569895 | -7.5847E+00 | 2.026719E+02 | -2.697091E+03 | 1.921504E+04 | -1.663989E+04 | -5.393357E+05 | 2.803448E+06 |
| 8 | -27.27253 | -4.999799E+00 | 6.751631E+01 | -9.280684E+02 | 7.954824E+03 | -3.875688E+04 | 8.940373E+04 | -2.45374E+04 |
| 9 | -10.28315 | -3.743632E+00 | 2.859772E+01 | -2.281186E+02 | 1.278101E+03 | -4.522034E+03 | 9.165264E+03 | -9.062636E+03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -1.459442E+07 | 1.874407E+01 |
| 2 | 1.229646E+08 | 0 |
| 4 | -8.582584E+07 | 0 |
| 5 | -4.104192E+06 | 0 |
| 6 | -6.82218E+06 | 0 |
| 7 | -4.349295E+06 | 0 |
| 8 | -1.771508E+05 | 0 |
| 9 | 2.609779E+03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.329 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 47.93 | mm | 0.383 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.14 | mm | 0.00912 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.54 | mm | 0.0603 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.92 | mm | 0.0794 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element1` (calculated 48.7587): very weak meniscus element, so the small
  index difference (patent at 555 nm, printed d-line index) changes its focal length strongly.
- **Doubtful value** `f_element4` (calculated 10.0652): patent's element focal length is at the 555
  nm reference; the printed index 1.642 is the d-line value.
