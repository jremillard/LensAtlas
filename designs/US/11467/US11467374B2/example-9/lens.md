# Telephoto lens, 7 elements, 1.158 mm, f/2.06

- lens: US11467374B2/example-9
- source: US11467374B2
- example: Example 9, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.158
- f_number: 2.06
- half_field_deg: 5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Fixed
focal length lens system and camera". It has 7 elements and 10 aspheric surfaces. The focal length
is 1.158 mm at f/2.06, with a half field of 5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.2513 | 0.8 | 1.83481 / 42.7 | element 1 |
| 2 | 5.2202 | 2.7694 | air |  |
| 3 | 4.85 | 0.75 | 1.53345 / 55.6 | element 2, asphere |
| 4 | 1.0109 | 1.9091 | air | asphere |
| 5 | 4.9036 | 2.6707 | 1.6397 / 23.5 | element 3, asphere |
| 6 | -14.2689 | 0.5157 | air | asphere |
| 7 | infinity | 0.2335 | air | stop |
| 8 | 3.4274 | 1.5 | 1.82115 / 24.1 | element 4, asphere |
| 9 | 1.1208 | 0.005 | 1.56732 / 42.8 | element 5, asphere |
| 10 | 1.1208 | 1.7741 | 1.61881 / 63.9 | element 6, asphere |
| 11 | -3.6912 | 0.1 | air | asphere |
| 12 | 3.4424 | 1.5051 | 1.55332 / 71.7 | element 7, asphere |
| 13 | 184.1616 | 1.0583 | air | asphere |
| 14 | infinity | 0.75 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.38021E-02 | 7.16311E-04 | -2.14591E-05 | 1.62117E-07 | 0 | 0 | -8.38726E-07 |
| 4 | -1.01671 | 3.4321E-03 | -3.28121E-03 | 1.33902E-06 | 4.69957E-05 | -1.23572E-05 | 7.33385E-06 | -8.38726E-07 |
| 5 | -16.9807 | 1.95728E-02 | -3.13949E-03 | 3.28661E-04 | 0 | 0 | 0 | 3.54291E-06 |
| 6 | 0 | -7.65546E-03 | 9.74388E-03 | -5.39896E-03 | 1.27479E-03 | -1.08204E-16 | 0 | 3.54291E-06 |
| 8 | 0 | -4.46275E-03 | -1.37673E-02 | 1.39554E-02 | -4.57916E-03 | -4.3244E-05 | -2.11347E-05 | 3.54291E-06 |
| 9 | -0.634491 | -6.29874E-02 | 5.84771E-03 | -5.63145E-03 | 2.93396E-04 | 8.41616E-05 | 2.30042E-05 | -1.57856E-05 |
| 10 | -0.634491 | -6.29874E-02 | 5.84771E-03 | -5.63145E-03 | 2.93396E-04 | 8.41616E-05 | 2.30042E-05 | -1.57856E-05 |
| 11 | 0 | 4.44012E-04 | -3.14884E-03 | 3.95695E-03 | -1.09932E-03 | -2.32146E-05 | 9.24499E-05 | -1.37651E-05 |
| 12 | -0.559604 | -5.67007E-03 | -4.2266E-04 | 2.45212E-04 | -2.37156E-05 | 6.195E-07 | 0 | 0 |
| 13 | 0 | 1.50272E-02 | -6.92155E-03 | 1.01281E-03 | -4.67558E-05 | -2.0118E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.1577 | mm | 0.006 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
