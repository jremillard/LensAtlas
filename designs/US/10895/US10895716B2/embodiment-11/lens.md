# Infrared lens, 6 elements, 6.2 mm, f/2.22

- lens: US10895716B2/embodiment-11
- source: US10895716B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 2.22
- half_field_deg: 21.9
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 6
elements and 12 aspheric surfaces. The focal length is 6.2 mm at f/2.22, with a half field of 21.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6 | air | stop |
| 2 | 1.705 | 0.976 | 1.536 / 56.1 | element 1, asphere |
| 3 | 69.85 | 0.067 | air | asphere |
| 4 | 7.662 | 0.199 | 1.657 / 18.7 | element 2, asphere |
| 5 | 2.716 | 0.426 | air | asphere |
| 6 | 5.277 | 0.456 | 1.567 / 28.2 | element 3, asphere |
| 7 | 7.346 | 0.181 | air | asphere |
| 8 | infinity | 0.504 | air |  |
| 9 | -5.692 | 0.305 | 1.657 / 18.7 | element 4, asphere |
| 10 | -4.508 | 0.035 | air | asphere |
| 11 | -4.428 | 0.25 | 1.617 / 23.5 | element 5, asphere |
| 12 | -49.523 | 1.048 | air | asphere |
| 13 | -4.75 | 0.452 | 1.657 / 18.7 | element 6, asphere |
| 14 | -84.672 | 0.28 | air | asphere |
| 15 | infinity | 0.21 | 1.508 / 64.2 |  |
| 16 | infinity | 0.314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.29064 | 2.4223E-03 | 7.7095E-04 | -7.1667E-03 | 5.7753E-03 | -3.0754E-03 | 5.3494E-04 | 0 |
| 3 | -15.198 | -1.2976E-01 | 1.9738E-01 | -1.3787E-01 | 4.5958E-02 | -5.6737E-03 | -1.2469E-04 | 0 |
| 4 | -85.032 | -1.6847E-01 | 3.5648E-01 | -2.2882E-01 | 5.1383E-02 | 7.5626E-03 | -4.0755E-03 | 0 |
| 5 | -7.3752 | -3.2403E-02 | 2.6074E-01 | -1.4769E-01 | 8.8233E-02 | -2.9434E-02 | -4.2214E-03 | 0 |
| 6 | 16.297 | -3.229E-02 | 6.6955E-02 | 2.0205E-02 | -3.3221E-03 | -1.3802E-02 | 7.4519E-03 | 0 |
| 7 | 23.149 | -6.369E-02 | 1.2329E-02 | 5.8675E-02 | -8.8325E-02 | 5.3348E-02 | -1.0754E-02 | 0 |
| 9 | 24.263 | -2.0421E-01 | 1.0219E-01 | -1.3066E+00 | 4.0796E+00 | -6.507E+00 | 4.9724E+00 | -1.4178E+00 |
| 10 | 11.588 | -3.1105E-01 | 1.5802E-01 | 5.1777E-01 | -1.4344E+00 | 1.2994E+00 | -4.6794E-01 | 5.7558E-02 |
| 11 | -1.1751 | -3.2356E-01 | 4.8745E-01 | 3.1277E-01 | -1.9154E+00 | 2.0016E+00 | -3.2902E-01 | -7.355E-01 |
| 12 | 1.4401 | -1.0792E-01 | 3.0938E-01 | -4.9627E-01 | 4.3559E-01 | -2.2867E-01 | 7.3435E-02 | -1.3602E-02 |
| 13 | -90 | -2.2274E-01 | 3.0177E-01 | -3.1346E-01 | 2.2874E-01 | -1.135E-01 | 3.7008E-02 | -7.5069E-03 |
| 14 | 12.203 | -1.5396E-01 | 1.6342E-01 | -1.3737E-01 | 7.8474E-02 | -3.0567E-02 | 7.9864E-03 | -1.3476E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 5.0465E-01 | -1.0261E-01 |
| 12 | 1.1087E-03 | 0 |
| 13 | 8.5536E-04 | -4.1801E-05 |
| 14 | 1.3382E-04 | -5.9429E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.24 | mm | 0.0259 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.5 | mm | 0.052 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 30.6 | mm | 0.245 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 29.9 | mm | 0.239 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.9 | mm | 0.0632 | printed | TABLE-US-00030 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.67 | mm | 0.0614 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
