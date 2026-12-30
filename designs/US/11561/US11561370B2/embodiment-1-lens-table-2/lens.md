# Miniature camera lens, 4 elements, 1.9 mm, f/2.08

- lens: US11561370B2/embodiment-1-lens-table-2
- source: US11561370B2
- example: Embodiment 1 lens table 2, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.9
- f_number: 2.08
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Optical imaging lens device". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.9 mm at f/2.08, with a half field of
44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.057767448 | air | stop |
| 2 | 1.34373826578 | 0.34359251 | 1.5445 / 55.99 | element 1, asphere |
| 3 | -18.5268840875 | 0.254816964 | air | asphere |
| 4 | -7.51814914845 | 0.224241029 | 1.6713 / 19.243 | element 2, asphere |
| 5 | 6.56282360258 | 0.116764115 | air | asphere |
| 6 | -1.07494190146 | 0.457682398 | 1.5445 / 55.99 | element 3, asphere |
| 7 | -0.51393955155 | 0.018923181 | air | asphere |
| 8 | 1.14357944078 | 0.352527336 | 1.5445 / 55.99 | element 4, asphere |
| 9 | 0.503527692812 | 0.638255686 | air | asphere |
| 10 | infinity | 0.145 | 1.518 / 64.2 |  |
| 11 | infinity | 0.211589564 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -82.7705 | 3.08728E+00 | -3.78722E+01 | 3.12392E+02 | -1.6357E+03 | 4.6532E+03 | -5.54256E+03 |
| 3 | 14.874 | -4.47437E-01 | -4.49341E+00 | 3.88552E+01 | -2.20044E+02 | 6.18958E+02 | -6.87038E+02 |
| 4 | -68.3118 | -1.25761E+00 | 3.50916E-01 | -2.06444E+01 | 1.1768E+02 | -1.66358E+02 | 3.19018E+01 |
| 5 | 76.5203 | -7.5898E-01 | 2.14399E+00 | -1.41033E+01 | 4.23696E+01 | -4.35033E+01 | 8.24935E+00 |
| 6 | -18.9847 | -1.03248E+00 | 7.42482E+00 | -3.01873E+01 | 7.03425E+01 | -7.92031E+01 | 3.22034E+01 |
| 7 | -0.854267 | 1.04452E+00 | -3.09791E+00 | 7.76739E+00 | -7.9101E+00 | 4.51131E+00 | -1.47454E+00 |
| 8 | -3.17657 | -7.24543E-01 | 1.0723E+00 | -1.1406E+00 | 7.44156E-01 | -2.52285E-01 | 3.42815E-02 |
| 9 | -4.56623 | -3.67673E-01 | 4.29899E-01 | -3.9014E-01 | 2.13154E-01 | -6.43494E-02 | 8.1765E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.9 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
