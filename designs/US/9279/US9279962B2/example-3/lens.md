# Miniature camera lens, 5 elements, 4.092 mm, f/2.05

- lens: US9279962B2/example-3
- source: US9279962B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.092
- f_number: 2.05
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
4.092 mm at f/2.05, with a half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06 | air | stop |
| 2 | 1.33237 | 0.586 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -31.65355 | 0.054 | air | asphere |
| 4 | -5.6012 | 0.25 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 5.00349 | 0.265 | air | asphere |
| 6 | -9.56049 | 0.282 | 1.63351 / 23.63 | element 3, asphere |
| 7 | -10.93035 | 0.515 | air | asphere |
| 8 | -2.8239 | 0.498 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.20981 | 0.789 | air | asphere |
| 10 | -1.22318 | 0.25 | 1.54488 / 54.87 | element 5, asphere |
| 11 | -99.98693 | 0.2 | air | asphere |
| 12 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.506 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.4872594 | 5.2089733E-01 | -3.9232645E+00 | 2.236342E+01 | -7.081548E+01 | 1.3165075E+02 | -1.4411779E+02 | 8.6302763E+01 |
| 3 | -9.9654561 | 3.0563812E-01 | -2.394005E+00 | 9.8368648E+00 | -2.405647E+01 | 3.5582129E+01 | -3.0691069E+01 | 1.358959E+01 |
| 4 | -12.821633 | -4.3135665E-01 | 9.7819968E+00 | -6.4424773E+01 | 2.2293304E+02 | -4.455454E+02 | 5.17989E+02 | -3.2573359E+02 |
| 5 | -17.50561 | 4.782225E-01 | -5.2210139E+00 | 3.2361952E+01 | -1.0661733E+02 | 2.0473102E+02 | -2.3019396E+02 | 1.4099403E+02 |
| 6 | -6.8244475 | 3.5551633E-01 | -5.4775517E+00 | 2.7572239E+01 | -8.6855532E+01 | 1.7232273E+02 | -2.0896856E+02 | 1.4146909E+02 |
| 7 | 12.979393 | 1.1867798E-01 | -2.5053922E+00 | 1.1437798E+01 | -3.1936946E+01 | 5.6406705E+01 | -6.092935E+01 | 3.664257E+01 |
| 8 | -17.679111 | 6.6875006E-02 | -1.4909012E+00 | 4.1868736E+00 | -5.8485906E+00 | 4.4097454E+00 | -1.5944757E+00 | 1.7217442E-01 |
| 9 | -2.0054967 | 4.7467943E-02 | -7.7125821E-01 | 2.346658E+00 | -3.6786415E+00 | 3.3026858E+00 | -1.668105E+00 | 4.5908837E-01 |
| 10 | -1.50406826 | 1.8886483E-01 | -6.8850567E-02 | 2.250271E-02 | -2.0948163E-01 | 2.5950557E-01 | -1.3000262E-01 | 2.9758806E-02 |
| 11 | 6.1037937 | 2.6348023E-02 | 3.9114416E-02 | -1.4067144E-01 | 1.3022761E-01 | -6.3369684E-02 | 1.7923288E-02 | -2.7995682E-03 |

| surface | A11 |
|---|---|
| 2 | -2.1944584E+01 |
| 3 | -2.2684794E+00 |
| 4 | 8.5720312E+01 |
| 5 | -3.6238434E+01 |
| 6 | -4.0855849E+01 |
| 7 | -9.3076677E+00 |
| 8 | 1.1457512E-02 |
| 9 | -6.1808885E-02 |
| 10 | -2.566419E-03 |
| 11 | 1.8662753E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.092 | mm | 0.0164 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.844 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. A
  number may be misprinted in the patent.
