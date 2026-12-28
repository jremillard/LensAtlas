# Wide-angle lens, 6 elements, 1.497 mm, f/1.8

- lens: US9709773B2/embodiment-5
- source: US9709773B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.497
- f_number: 1.8
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 1.497 mm at
f/1.8, with a half field of 70 degrees.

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
- Half field: 70.0022 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.21922 | 0.991456 | 1.54 / 59.7 | element 1, asphere |
| 2 | 0.95543 | 2.732271 | air | asphere |
| 3 | 3.23928 | 2.179992 | 1.633 / 23.4 | element 2, asphere |
| 4 | 3.50614 | 0.319077 | air | asphere |
| 5 | infinity | -0.15682 | air | stop |
| 6 | 3.42402 | 1.093467 | 1.54 / 59.7 | element 3, asphere |
| 7 | -3.30227 | 0.070932 | air | asphere |
| 8 | 6.54595 | 0.833608 | 1.55 / 56.5 | element 4, asphere |
| 9 | -3.44009 | 0.23632 | air | asphere |
| 10 | -3.04446 | 0.2 | 1.65 / 21.4 | element 5, asphere |
| 11 | 11.73985 | 0.162925 | air | asphere |
| 12 | 3.68452 | 2.179099 | 1.565 / 58 | element 6, asphere |
| 13 | -3.78725 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.463183 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.103779 | -4.43021E-04 | 3.91576E-05 | 4.14477E-07 | -7.09596E-08 | 1.55977E-09 | -3.99158E-12 |
| 2 | -0.852106 | -1.70104E-02 | 1.01012E-03 | -5.85294E-04 | 1.21414E-04 | 6.86472E-07 | 2.90386E-08 |
| 3 | -7.160232 | 2.25125E-02 | -5.47536E-03 | 1.03515E-03 | -2.14245E-04 | 8.86157E-08 | 1.78805E-10 |
| 4 | -2.795677 | 7.57331E-02 | 1.50783E-03 | -2.80812E-03 | -2.25697E-03 | -6.4823E-07 | -6.10718E-12 |
| 6 | 6.142008 | 3.87899E-02 | -1.20056E-02 | -9.91243E-04 | -4.61103E-03 | 2.72411E-07 | -5.85547E-12 |
| 7 | 1.098548 | -4.09103E-03 | 9.57725E-03 | 2.41386E-03 | 2.05835E-03 | -3.945E-10 | -4.98841E-12 |
| 8 | -7.952001 | -7.09448E-03 | 2.05714E-03 | 2.51533E-03 | -1.1319E-03 | -3.95958E-10 | -5.64887E-12 |
| 9 | -30.879394 | -7.41044E-02 | -9.4172E-03 | -2.82675E-03 | 4.10373E-03 | -3.94651E-10 | -5.8118E-12 |
| 10 | -17.721214 | -2.29038E-02 | -6.30316E-02 | 2.01491E-02 | -2.92559E-03 | -3.96674E-10 | -6.88038E-12 |
| 11 | 34.463941 | -4.4733E-02 | 1.51301E-02 | -3.71802E-03 | 2.67939E-05 | 4.9325E-07 | -5.05495E-12 |
| 12 | -28.003641 | -4.71913E-02 | 1.5633E-02 | -7.51377E-03 | 2.53934E-03 | -5.2505E-04 | -4.53305E-12 |
| 13 | -14.018085 | 1.76657E-02 | -5.99345E-03 | 6.88652E-04 | -3.69661E-05 | -5.20805E-07 | -4.3254E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.49716 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.55273 | mm | 0.0204 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.9569 | mm | 0.128 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.2915 | mm | 0.0263 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.21184 | mm | 0.0337 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.66873 | mm | 0.0293 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.68373 | mm | 0.0295 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated 16.1366): table data give 16.137, printed 15.9569;
  fits an index at 555 nm, not the listed one.
- **Doubtful value** `f_element5` (calculated -3.69956): table data give -3.6996, printed -3.66873;
  fits an index at 555 nm.
