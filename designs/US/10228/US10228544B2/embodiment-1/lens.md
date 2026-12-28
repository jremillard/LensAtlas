# Wide-angle lens, 8 elements, 5.395 mm, f/1.2

- lens: US10228544B2/embodiment-1
- source: US10228544B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.395
- f_number: 1.2
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 8 elements and 15 aspheric surfaces. The focal length is 5.395 mm at
f/1.2, with a half field of 55 degrees.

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
- Half field: 55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.10442007 | 3.18 | 1.565 / 58 | element 1 |
| 2 | 5.320562553 | 24.134 | air | asphere |
| 3 | infinity | -1.783 | air | stop |
| 4 | 13.43633803 | 3.99 | 1.583 / 30.2 | element 2, asphere |
| 5 | -21.01336968 | 0.48 | air | asphere |
| 6 | 20.93757518 | 2.259 | 1.565 / 58 | element 3, asphere |
| 7 | 61.98504985 | 0.712 | air | asphere |
| 8 | -20.77669725 | 1.878 | 1.661 / 20.4 | element 4, asphere |
| 9 | 8.099983384 | 0.234 | air | asphere |
| 10 | 12.45426537 | 2.551 | 1.565 / 58 | element 5, asphere |
| 11 | -25.62260651 | 0.05 | air | asphere |
| 12 | 9.802286731 | 3.772 | 1.565 / 58 | element 6, asphere |
| 13 | 54.30873521 | 0.05 | air | asphere |
| 14 | 30.35740823 | 3.236 | 1.514 / 56.8 | element 7, asphere |
| 15 | -79.78586782 | 1.278 | air | asphere |
| 16 | -52.80596025 | 0.927 | 1.661 / 20.4 | element 8, asphere |
| 17 | 1076.551341 | 1 | air | asphere |
| 18 | infinity | 0.2 | 1.517 / 64.2 |  |
| 19 | infinity | 3.461 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.6347312 | -6.373974E-05 | -3.330954E-07 | -1.225711E-08 | 1.01938E-10 |
| 4 | -0.1241374 | 1.7577E-05 | -7.76874E-08 | -8.480514E-09 | 1.014779E-10 |
| 5 | -3.925011 | 1.645307E-04 | -2.230896E-06 | -9.713856E-09 | 3.19431E-10 |
| 6 | -12.3923 | -1.638014E-04 | 3.137297E-06 | -5.543217E-08 | 4.404053E-11 |
| 7 | -357.6321 | -5.472226E-04 | 1.041401E-07 | 5.418047E-09 | -2.150144E-10 |
| 8 | 4.660401 | -6.45876E-05 | -4.557334E-06 | 1.153474E-07 | -8.824977E-10 |
| 9 | -1.41908 | -4.511984E-04 | 8.036379E-06 | -1.013564E-07 | 9.022617E-10 |
| 10 | 1.160063 | 1.086597E-04 | -5.142695E-06 | 1.029807E-07 | -1.163426E-09 |
| 11 | -1.787274 | 6.054571E-04 | 7.623918E-06 | -1.174933E-07 | 1.684909E-10 |
| 12 | -3.359494 | -3.568053E-05 | 4.57309E-07 | 8.372695E-08 | -5.325352E-10 |
| 13 | 24.80422 | -2.309982E-04 | 1.039199E-05 | -1.687118E-07 | 7.972063E-10 |
| 14 | 18.96298 | 6.114576E-04 | 6.870081E-06 | -2.542782E-07 | 3.090262E-09 |
| 15 | 50 | 4.127602E-05 | 8.686605E-06 | -1.910974E-08 | 1.61876E-09 |
| 16 | -42.77708 | -5.583548E-03 | 1.94811E-04 | -1.486947E-05 | -6.501246E-08 |
| 17 | -50 | 1.240671E-04 | -4.949077E-05 | 2.088854E-06 | -1.438383E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.3947 | mm | 0.0216 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -12.832 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.6 | mm | 0.117 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 54.695 | mm | 0.438 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.519 | mm | 0.0682 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.154 | mm | 0.121 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 20.476 | mm | 0.164 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 43.076 | mm | 0.345 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -75.465 | mm | 0.604 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element4` (calculated -8.59439): printed -8.519 is the value at the 555 nm
  reference wavelength; the table's d-line index gives -8.594.
- **Doubtful value** `f_element8` (calculated -76.1278): printed -75.465 is the value at the 555 nm
  reference wavelength; the table's d-line index gives -76.128.
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.
