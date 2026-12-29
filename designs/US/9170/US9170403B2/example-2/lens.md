# Miniature camera lens, 5 elements, 3.23 mm

- lens: US9170403B2/example-2
- source: US9170403B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.23
- f_number: 2.04
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.23 mm.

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
- Half field: 43.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.42005 | 0.378 | 1.53391 / 55.89 | element 1, asphere |
| 2 | 2.65138 | 0.06 | air | asphere |
| 3 | infinity | 0.201 | air | stop |
| 4 | 5.04958 | 0.3 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.55278 | 0.1 | air | asphere |
| 6 | 3.41599 | 0.538 | 1.53391 / 55.89 | element 3, asphere |
| 7 | -16.96972 | 0.283 | air | asphere |
| 8 | 5.02639 | 0.347 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -4.53903 | 0.47 | air | asphere |
| 10 | 6.01218 | 0.542 | 1.53391 / 55.89 | element 5, asphere |
| 11 | 1.15918 | 0.6 | air | asphere |
| 12 | infinity | 0.092 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.117 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.03688 | 1.13346E-02 | -1.74264E-02 | -5.43141E-01 | 2.63453E+00 | -5.36357E+00 | 4.77618E+00 | -1.07701E+00 |
| 2 | 5.76779 | 1.22454E-02 | -1.64688E-01 | 1.03526E-01 | -4.09774E-01 | 8.19402E-01 | -1.09928E+00 | 5.99782E-01 |
| 4 | 1.63265 | 9.29142E-02 | -1.28469E+00 | 5.44632E+00 | -1.64301E+01 | 2.89953E+01 | -2.89619E+01 | 1.42087E+01 |
| 5 | -18.4632 | 1.31741E-01 | -1.32243E+00 | 5.13173E+00 | -1.25929E+01 | 1.88854E+01 | -1.72811E+01 | 9.0429E+00 |
| 6 | -7.3589 | -3.14869E-02 | 7.65602E-02 | -1.18064E+00 | 4.42384E+00 | -8.2173E+00 | 8.11868E+00 | -3.90809E+00 |
| 7 | 48.0319 | -1.06906E-01 | 6.15188E-01 | -3.34843E+00 | 8.09585E+00 | -1.12854E+01 | 9.21241E+00 | -4.10335E+00 |
| 8 | 5.30453 | 2.88455E-02 | -4.01473E-01 | 7.54143E-01 | -1.40261E+00 | 1.58676E+00 | -1.05877E+00 | 3.30224E-01 |
| 9 | -5.05442 | -1.25295E-02 | -6.24693E-02 | -2.07484E-01 | 1.02927E+00 | -1.85272E+00 | 1.68075E+00 | -7.29581E-01 |
| 10 | -12.3106 | 7.00101E-02 | -8.22827E-01 | 6.29501E-01 | -1.40765E-02 | -1.47729E-01 | 8.55657E-02 | -2.94186E-02 |
| 11 | -5.85157 | 8.37355E-02 | -4.73144E-01 | 4.87833E-01 | -1.91488E-01 | -7.40403E-03 | 3.1318E-02 | -9.84398E-03 |

| surface | A10 |
|---|---|
| 1 | -5.97604E-01 |
| 2 | -2.25159E-01 |
| 4 | -2.20041E+00 |
| 5 | -2.03372E+00 |
| 6 | 6.76344E-01 |
| 7 | 7.90095E-01 |
| 8 | -2.17334E-02 |
| 9 | 1.18177E-01 |
| 10 | 4.63354E-03 |
| 11 | 1.0279E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.23 | mm | 0.0129 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.78 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
