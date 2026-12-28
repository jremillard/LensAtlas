# Miniature camera lens, 5 elements, 6.17 mm, f/2.4

- lens: US12124005B2/example-6
- source: US12124005B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.17
- f_number: 2.4
- half_field_deg: 20.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 6.17 mm at f/2.4, with a half field of 20.1
degrees.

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
- Half field: 20.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.7025 | air | stop |
| 2 | 1.4485 | 0.9545 | 1.544 / 56.44 | element 1, asphere |
| 3 | 14.5071 | 0.135 | air | asphere |
| 4 | 3.3989 | 0.205 | 1.671 / 19.24 | element 2, asphere |
| 5 | 1.7105 | 0.295 | air | asphere |
| 6 | 4.9753 | 0.222 | 1.535 / 55.69 | element 3, asphere |
| 7 | 3.0128 | 1.6468 | air | asphere |
| 8 | -3.5111 | 0.25 | 1.544 / 56.44 | element 4, asphere |
| 9 | 11.1506 | 0.098 | air | asphere |
| 10 | -14.0499 | 0.6838 | 1.671 / 19.24 | element 5, asphere |
| 11 | -4.3304 | 0.2834 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3673 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.04282371 | 3.20575E-03 | -4.622785E-02 | 2.137049E-01 | -5.834762E-01 | 9.176822E-01 | -8.490601E-01 | 4.522977E-01 |
| 3 | 0 | -9.51113E-02 | 4.256728E-01 | -1.529655E+00 | 4.108154E+00 | -6.990473E+00 | 7.333157E+00 | -4.608281E+00 |
| 4 | 6.348333 | -3.319156E-01 | 1.082934E+00 | -3.569635E+00 | 1.181807E+01 | -2.669824E+01 | 3.752242E+01 | -3.154688E+01 |
| 5 | 2.78777 | -3.403563E-01 | 8.470987E-01 | -6.795961E-01 | -5.306505E+00 | 3.848555E+01 | -1.18282E+02 | 1.938395E+02 |
| 6 | 10.27678 | 2.334568E-04 | 3.303585E-01 | -1.595568E+00 | 1.431611E+01 | -6.909598E+01 | 1.888896E+02 | -2.936889E+02 |
| 7 | 1.875369 | 1.057963E-01 | 3.238804E-01 | -2.420271E+00 | 1.636205E+01 | -6.512658E+01 | 1.522144E+02 | -2.014805E+02 |
| 8 | 3.771771 | -1.624697E-01 | 7.951258E-04 | 2.274118E-01 | -5.53604E-01 | 8.372951E-01 | -7.984979E-01 | 4.387508E-01 |
| 9 | -10 | -9.212501E-02 | -1.132801E-01 | 1.447197E-01 | -4.063639E-02 | -7.433878E-03 | -1.500718E-02 | 1.921318E-02 |
| 10 | 41.91399 | 3.978002E-02 | -1.527106E-01 | 1.56449E-01 | -5.265836E-02 | -1.804212E-02 | 2.088253E-02 | -6.982947E-03 |
| 11 | -7.205161 | -3.230138E-02 | -5.069449E-02 | 1.253895E-01 | -1.409476E-01 | 9.373513E-02 | -3.811217E-02 | 9.285929E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.268414E-01 | 1.417229E-02 |
| 3 | 1.589302E+00 | -2.312762E-01 |
| 4 | 1.449065E+01 | -2.792922E+00 |
| 5 | -1.632042E+02 | 5.497474E+01 |
| 6 | 2.433737E+02 | -8.354145E+01 |
| 7 | 1.36031E+02 | -3.37595E+01 |
| 8 | -1.241263E-01 | 1.396277E-02 |
| 9 | -6.866842E-03 | 8.271802E-04 |
| 10 | 1.049933E-03 | -5.987902E-05 |
| 11 | -1.243847E-03 | 7.032617E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.17 | mm | 0.0247 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.1 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
