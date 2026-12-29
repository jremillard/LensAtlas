# Miniature camera lens, 5 elements, 4.39 mm

- lens: US9201218B2/example-9
- source: US9201218B2
- example: Example 9, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.39
- f_number: 2.81
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
4.39 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.469 | 0.39 | 1.53391 / 55.89 | element 1, asphere |
| 3 | 10.465 | 0.3 | air | asphere |
| 4 | -6.0035 | 0.35 | 1.6352 / 21.95 | element 2, asphere |
| 5 | -104.783 | 0.27 | air | asphere |
| 6 | -9.8975 | 0.57 | 1.53391 / 55.89 | element 3, asphere |
| 7 | -12.5354 | 0.46 | air | asphere |
| 8 | -3.6728 | 0.38 | 1.6352 / 21.95 | element 4, asphere |
| 9 | -6.1174 | 0.1 | air | asphere |
| 10 | 1.9437 | 1.04 | 1.53391 / 55.89 | element 5, asphere |
| 11 | 1.5725 | 0.49 | air | asphere |
| 12 | infinity | 0.14 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -24.074051 | -1.7267984E-02 | 1.3554484E+00 | -4.0743393E+00 | 1.7418071E+01 | -7.6588985E+01 | 2.1700923E+02 | -3.5258181E+02 |
| 3 | -44.361386 | -5.5049453E-02 | 1.2350644E+00 | -1.2362109E+01 | 6.4029638E+01 | -1.7562854E+02 | 1.6272177E+02 | 4.9668781E+02 |
| 4 | -42.095297 | 5.0129463E-03 | -3.4609187E-02 | 5.5041263E-02 | -2.539108E-01 | 5.1398004E-01 | 2.7066578E+00 | -1.0694091E+01 |
| 5 | -75.422301 | 4.99516E-02 | -6.6836562E-01 | 4.9357265E+00 | -1.7674046E+01 | 2.4012423E+01 | 4.0602672E+01 | -2.1213126E+02 |
| 6 | -2.7055356 | -6.1046197E-02 | 1.9044223E-01 | -4.434982E-01 | -3.9086412E+00 | 1.9449963E+01 | -3.4578328E+01 | 9.7958592E+00 |
| 7 | -13.275507 | 2.3330056E-02 | -5.0662386E-01 | 2.7453463E+00 | -9.2365474E+00 | 1.804875E+01 | -2.1650148E+01 | 1.3764769E+01 |
| 8 | -0.28575378 | 1.5579094E-01 | -1.5684699E-01 | 6.3718496E-01 | -5.6800513E-01 | -1.024757E+00 | 1.1650653E+00 | 1.147659E+00 |
| 9 | -3.8179769 | 1.2128847E-01 | 4.8219675E-02 | -5.2034869E-01 | 1.2671344E+00 | -1.871792E+00 | 1.4283804E+00 | -3.9135851E-01 |
| 10 | -9.5071436 | 1.7460956E-01 | -9.2584787E-01 | 2.1822043E+00 | -4.0034188E+00 | 4.6904458E+00 | -3.0882565E+00 | 7.2680923E-01 |
| 11 | -5.2278163 | 1.2623616E-01 | -6.033465E-01 | 1.076789E+00 | -1.2545715E+00 | 8.2996362E-01 | -8.529845E-02 | -3.5837216E-01 |

| surface | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|
| 2 | 2.4347932E+02 | 1.6593195E+02 | -4.8069931E+02 | 3.7562728E+02 | -1.0704515E+02 |
| 3 | -2.0413014E+03 | 3.4495077E+03 | -3.2397971E+03 | 1.6555658E+03 | -3.6104608E+02 |
| 4 | 6.0999475E+00 | 2.8768544E+01 | -6.2705167E+01 | 5.1014342E+01 | -1.5470461E+01 |
| 5 | 3.3838443E+02 | -2.1431275E+02 | -3.7878214E+01 | 1.1937192E+02 | -4.4560784E+01 |
| 6 | 5.8822528E+01 | -9.639452E+01 | 6.0384495E+01 | -1.2189966E+01 | -1.1627571E+00 |
| 7 | 9.9270297E-01 | -1.0050417E+01 | 8.4555548E+00 | -3.1457528E+00 | 4.488239E-01 |
| 8 | -2.1244802E+00 | 4.5736917E-01 | 8.4698323E-01 | -6.0463749E-01 | 1.2289106E-01 |
| 9 | -1.4142568E-01 | 9.8200254E-02 | 8.2309365E-03 | -1.5553344E-02 | 2.7551817E-03 |
| 10 | 4.5719118E-01 | -4.4601697E-01 | 1.6252842E-01 | -2.899498E-02 | 2.0957035E-03 |
| 11 | 3.3988486E-01 | -1.5724847E-01 | 4.154297E-02 | -5.9900538E-03 | 3.6668454E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.39 | mm | 0.0176 | printed | TABLE-US-00017 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.12 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 1.13862): printed Bf=1.12 is the table distance
  (0.49+0.14/1.516+0.54); the paraxial focus is 1.139.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
