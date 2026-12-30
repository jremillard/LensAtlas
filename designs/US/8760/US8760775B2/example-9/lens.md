# Miniature camera lens, 5 elements, 3.73 mm, f/2.77

- lens: US8760775B2/example-9
- source: US8760775B2
- example: Example 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 2.77
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.73 mm
at f/2.77.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 2.77 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image: surface 13, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2024 | 0.437 | 1.533914 / 55.89 | element 1, asphere |
| 2 | -288.5212 | 0.0999 | air | asphere |
| 3 | -2.4034 | 0.35 | 1.633506 / 23.63 | element 2, asphere |
| 4 | -103.5539 | 0.1214 | air | asphere |
| 5 | 2.7377 | 0.3998 | 1.533914 / 55.89 | element 3, asphere |
| 6 | 7.3274 | 0.6843 | air | asphere |
| 7 | 4.9502 | 0.4999 | 1.533914 / 55.89 | element 4, asphere |
| 8 | 0.7929 | 0.0999 | air | asphere |
| 9 | 0.9883 | 0.3998 | 1.533914 / 55.89 | element 5, asphere |
| 10 | 1.8288 | 0.4 | air | asphere |
| 11 | infinity | 0.1 | 1.516330 / 64.14 | filter or cover glass |
| 12 | infinity | 0.283648 | air |  |
| 13 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -15.36148 | -1.390353E-01 | 2.163594E+00 | -3.602293E+00 | -3.841098E+00 | 8.37142E+00 | 1.162818E+02 | -5.833364E+02 | 1.309271E+03 | -2.039604E+03 | 3.22752E+03 | -4.82563E+03 | 4.669589E+03 | -2.222477E+03 | 3.312668E+02 |
| 2 | -57.99096 | -8.139758E-02 | 8.664554E-01 | -9.997452E+00 | 6.78571E+01 | -3.036302E+02 | 8.365187E+02 | -1.155493E+03 | -1.541161E+02 | 2.817973E+03 | -2.363061E+03 | -3.619728E+03 | 8.451995E+03 | -6.208581E+03 | 1.636478E+03 |
| 3 | -93.71729 | 1.932863E-01 | -2.220919E+00 | 4.356374E+00 | 5.573964E+00 | -2.763068E+01 | 9.529336E+00 | 6.971251E+01 | -4.969847E+01 | -1.368524E+02 | 1.862568E+02 | -4.577974E+01 | 7.171138E+01 | -1.652244E+02 | 8.007138E+01 |
| 4 | -30.16038 | 4.542397E-02 | -5.615952E-01 | 9.7209E-01 | 1.899871E+00 | -4.514009E+00 | 2.565167E+00 | -2.183608E+00 | 1.521117E+01 | -3.410177E+01 | 3.533787E+01 | -8.26476E+00 | -1.337659E+01 | 5.954027E+00 | 9.118274E-01 |
| 5 | -101 | -7.078459E-02 | 6.290423E-01 | -4.438454E+00 | 1.374038E+01 | -2.596491E+01 | 2.921953E+01 | -1.112273E+01 | -7.893429E+00 | 8.511505E+00 | -4.001582E+01 | 9.329459E+01 | -5.376208E+01 | -2.541532E+01 | 2.342703E+01 |
| 6 | 30.33736 | 3.725196E-02 | -4.960033E-01 | 2.081341E-01 | -5.25255E-01 | 3.663841E+00 | -6.507464E+00 | 1.715749E+00 | 2.294562E+00 | 8.389032E+00 | -1.398227E+01 | -4.522347E-01 | 6.321804E+00 | 2.239999E+00 | -2.913192E+00 |
| 7 | -101 | -1.773478E-01 | 2.472891E-01 | -2.646392E+00 | 5.120188E+00 | -8.270335E-01 | -9.105358E+00 | 8.699961E+00 | -1.184386E+01 | 3.277908E+01 | -2.312616E+01 | -3.104834E+01 | 5.179632E+01 | -2.400159E+01 | 3.217577E+00 |
| 8 | -12.323 | -3.914425E-01 | 9.852826E-02 | -4.57767E-01 | -1.36803E-01 | 1.157392E+00 | -1.085419E+00 | 6.789719E-01 | -5.662428E-01 | 1.934824E-01 | 1.637756E-01 | -6.626517E-02 | -7.202904E-02 | 4.424766E-02 | -6.229037E-03 |
| 9 | -29.57932 | 2.06667E-01 | -1.732257E+00 | -3.024395E-01 | 3.1469E+00 | -5.028466E-01 | -1.959576E+00 | -2.613146E-01 | 1.936979E+00 | -8.393665E-01 | -2.008488E-01 | 2.084176E-01 | -2.990048E-02 | -7.227979E-03 | 1.69308E-03 |
| 10 | -4.30857 | 1.078056E-01 | -1.740583E+00 | 1.881894E+00 | 6.536518E-01 | -1.64669E+00 | 5.960906E-02 | 7.435696E-01 | -2.144187E-01 | -7.704575E-02 | -1.524092E-02 | 4.341265E-02 | -9.679617E-03 | -1.654567E-03 | 5.45238E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table prints 0.7144 for the last distance. There the rays do not meet: they come together
  0.2836 behind the last surface, and that distance is used here. The printed one may belong to
  another focus setting or be a misprint.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
