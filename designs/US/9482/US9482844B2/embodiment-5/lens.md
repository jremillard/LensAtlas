# Miniature camera lens, 5 elements, 3.54 mm, f/2.07

- lens: US9482844B2/embodiment-5
- source: US9482844B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.54
- f_number: 2.07
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.54 mm at f/2.07, with a half field of 39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.298 | air | stop |
| 2 | 1.374 | 0.592 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.541 | 0.056 | air | asphere |
| 4 | 7.92 | 0.22 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.561 | 0.336 | air | asphere |
| 6 | 10.078 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 7 | 8.806 | 0.284 | air | asphere |
| 8 | -4.559 | 0.632 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.149 | 0.607 | air | asphere |
| 10 | -5.251 | 0.3 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.678 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.241 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.6219 | 1.8105E-01 | -1.2083E-01 | 4.2925E-01 | -1.131E+00 | 1.5668E+00 | -8.5912E-01 | 0 |
| 3 | -93.743 | -2.465E-01 | 5.3964E-01 | 7.1018E-02 | -1.9078E+00 | 2.2802E+00 | -9.7615E-01 | 0 |
| 4 | -31.838 | -4.2193E-01 | 1.3376E+00 | -1.7123E+00 | 7.0064E-01 | -6.3333E-02 | 0 | 0 |
| 5 | -12.312 | -1.2059E-01 | 7.8209E-01 | -9.6635E-01 | 4.9877E-01 | 5.3517E-02 | 0 | 0 |
| 6 | -1.6184 | -3.6576E-01 | 1.1966E-01 | -1.462E-01 | 2.7268E-01 | -5.7145E-02 | 0 | 0 |
| 7 | 3.1182 | -2.6668E-01 | 8.83E-02 | -5.2913E-02 | 6.835E-02 | -2.412E-03 | 0 | 0 |
| 8 | 4.0658 | -3.2013E-04 | 9.2447E-02 | -4.8024E-02 | 1.045E-02 | -1.1006E-03 | 0 | 0 |
| 9 | -2.6749 | -4.9289E-02 | 1.6521E-02 | 9.8059E-02 | -6.7764E-02 | 1.6256E-02 | -1.1633E-03 | -5.3969E-05 |
| 10 | 3.5801 | -2.1612E-01 | 2.4255E-01 | -1.726E-01 | 7.3629E-02 | -1.7443E-02 | 2.1356E-03 | -1.059E-04 |
| 11 | -12.619 | -1.1262E-01 | 7.8728E-02 | -4.0422E-02 | 1.2419E-02 | -2.2561E-03 | 2.2316E-04 | -9.1479E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.54 | mm | 0.0142 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.02 | mm | 0.0482 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -117.79 | mm | 0.942 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.46 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.944483). The patent means something else, or the number was misread.
