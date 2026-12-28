# Wide-angle lens, 5 elements, 2.81 mm, f/1.8

- lens: US10754125B2/example-7
- source: US10754125B2
- example: Example 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.81
- f_number: 1.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 12
aspheric surfaces. The focal length is 2.81 mm at f/1.8, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0325 | air | stop |
| 2 | 2.6482 | 0.4779 | 1.544 / 55.86 | element 1, asphere |
| 3 | 21.3167 | 0.2448 | air | asphere |
| 4 | 4.4669 | 0.4057 | 1.535 / 55.66 | element 2, asphere |
| 5 | -26.302 | 0.2268 | air | asphere |
| 6 | -2.0213 | 0.3 | 1.661 / 20.37 | element 3, asphere |
| 7 | -13.4597 | 0.0208 | air | asphere |
| 8 | -10.3341 | 0.4783 | 1.544 / 55.86 | element 4, asphere |
| 9 | -2.0235 | 0.02 | air | asphere |
| 10 | infinity | 0.36 | 1.661 / 20.37 | asphere |
| 11 | infinity | 0.0264 | air | asphere |
| 12 | 0.7824 | 0.4857 | 1.535 / 55.66 | element 5, asphere |
| 13 | 0.6782 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.5669 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.472955 | -9.148951E-02 | -1.003969E-02 | -1.175108E-01 | 0 | 0 | 0 | 0 |
| 3 | 0 | -1.626906E-01 | -1.270262E-01 | 6.505164E-02 | -2.950093E-02 | 0 | 0 | 0 |
| 4 | -1 | -1.643676E-01 | -1.405476E-02 | -4.758153E-01 | 3.91398E-01 | 0 | 0 | 0 |
| 5 | -0.9999999 | -1.499051E-01 | -8.795773E-03 | -5.995714E-01 | 6.759232E-01 | -1.271616E-01 | 2.139518E-02 | -3.626468E-02 |
| 6 | -1 | -5.78455E-01 | 1.580392E+00 | -4.789919E+00 | 9.854858E+00 | -1.118269E+01 | 6.626144E+00 | -1.60428E+00 |
| 7 | 0 | -2.334739E-02 | -2.640383E-02 | -1.621203E+00 | 4.023703E+00 | -3.926083E+00 | 1.752123E+00 | -2.944286E-01 |
| 8 | -12.32784 | 6.13763E-01 | -1.040908E+00 | 8.735916E-01 | -4.017928E-01 | 8.951159E-02 | -2.211894E-03 | -2.863722E-03 |
| 9 | -33.60798 | -2.488437E-01 | 1.20818E+00 | -1.912512E+00 | 1.470622E+00 | -6.01995E-01 | 1.267435E-01 | -1.088079E-02 |
| 10 | 0 | 7.583641E-01 | -1.191706E+00 | 1.064228E+00 | -6.563438E-01 | 2.467789E-01 | -4.839913E-02 | 3.72305E-03 |
| 11 | 0 | 5.726725E-01 | -7.104699E-01 | 4.208414E-01 | -1.561038E-01 | 3.653295E-02 | -4.788211E-03 | 2.605478E-04 |
| 12 | -2.148448 | -2.862441E-01 | 4.4757E-02 | 1.595003E-02 | -5.046308E-03 | 2.044365E-04 | 5.760857E-05 | -4.902575E-06 |
| 13 | -2.508419 | -2.262405E-01 | 1.007643E-01 | -2.624835E-02 | 3.943571E-03 | -3.099407E-04 | 7.457861E-06 | 2.946515E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.81 | mm | 0.0112 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.0 deg | 3.26 | mm | 0.0652 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
