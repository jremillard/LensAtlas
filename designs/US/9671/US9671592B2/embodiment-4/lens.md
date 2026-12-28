# Wide-angle lens, 5 elements, 2.949 mm, f/2

- lens: US9671592B2/embodiment-4
- source: US9671592B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.949
- f_number: 2
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.949 mm at f/2,
with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.142381 | air | stop |
| 2 | 1.91908 | 0.302344 | 1.565 / 54.5 | element 1, asphere |
| 3 | 4.87582 | 0.301678 | air | asphere |
| 4 | -10.9479 | 0.463966 | 1.565 / 58 | element 2, asphere |
| 5 | -13.7769 | 0.0615 | air | asphere |
| 6 | 3.83783 | 0.2 | 1.65 / 21.4 | element 3, asphere |
| 7 | 9.57163 | 0.370337 | air | asphere |
| 8 | -2.01627 | 1.285708 | 1.565 / 58 | element 4, asphere |
| 9 | -0.8499 | 0.05 | air | asphere |
| 10 | 2.59911 | 0.587286 | 1.632 / 23.4 | element 5, asphere |
| 11 | 0.79879 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.338295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -14.211949 | 2.42647E-01 | -3.22098E-01 | 3.34837E-01 | -2.31586E-01 | 6.02349E-10 | 1.92128E-08 |
| 3 | 9.176666 | -2.05817E-02 | -9.42406E-02 | 1.78477E-01 | -4.22825E-01 | 2.57483E-01 | -2.25653E-08 |
| 4 | -50 | -5.24405E-02 | -1.33408E-01 | 1.81674E-01 | -2.69281E-01 | -3.0893E-09 | 1.48799E-08 |
| 5 | 50 | -4.45665E-01 | 4.95409E-01 | -9.23166E-01 | 8.52543E-01 | -3.60627E-01 | -6.82102E-10 |
| 6 | -48.10239 | -3.87259E-01 | 1.31949E-01 | -3.95842E-02 | -6.13889E-01 | 5.24478E-01 | -1.61505E-02 |
| 7 | -50 | -1.59142E-01 | 4.36712E-02 | 3.39187E-02 | -1.06632E-01 | 4.17725E-02 | 1.22911E-02 |
| 8 | 1.452197 | -7.42195E-02 | 4.2057E-02 | 2.13734E-02 | 1.84734E-01 | -2.64744E-01 | 9.65401E-02 |
| 9 | -2.35283 | -8.8353E-02 | 1.20653E-02 | -4.02883E-03 | 1.28522E-03 | -2.70673E-05 | 3.21213E-05 |
| 10 | -50 | -2.65408E-02 | 6.71431E-03 | -6.17951E-03 | 2.07124E-03 | -2.83773E-04 | 1.16294E-05 |
| 11 | -5.052214 | -2.53007E-02 | 3.76908E-03 | -5.44226E-04 | 1.60264E-05 | 3.90835E-06 | -3.23128E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94852 | mm | 0.0118 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.38335 | mm | 0.0431 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -100 | mm | 0.8 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.64133 | mm | 0.0771 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.85321 | mm | 0.0148 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.07403 | mm | 0.0166 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 9.72274): patent's f3 is for its 555 nm reference
  wavelength, indices are d-line.
