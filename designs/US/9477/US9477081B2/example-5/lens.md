# Wide-angle lens, 12 elements, 2.32 mm, f/1.84

- lens: US9477081B2/example-5
- source: US9477081B2
- example: Example 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.32
- f_number: 1.84
- half_field_deg: 55.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 12 elements and 4 aspheric surfaces. The focal length is 2.32 mm at f/1.84, with a half field of
55.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.3684 | 0.9 | 1.76802 / 49.24 | element 1, asphere |
| 2 | 9.8845 | 5.562 | air | asphere |
| 3 | 14.54922 | 2.102 | 1.85026 / 32.27 | element 2 |
| 4 | 4.76284 | 3.263 | air |  |
| 5 | -14.40439 | 0.919 | 1.43875 / 94.93 | element 3 |
| 6 | 7.17813 | 1.203 | air |  |
| 7 | 370.36612 | 0.81 | 1.43875 / 94.93 | element 4 |
| 8 | 6.21441 | 3.8 | 1.57501 / 41.5 | element 5 |
| 9 | -16.16775 | 0.2 | air |  |
| 10 | 11.89219 | 5.409 | 1.84666 / 23.78 | element 6 |
| 11 | 4.67295 | 3.221 | 1.6398 / 34.46 | element 7 |
| 12 | -40.07584 | 1 | air |  |
| 13 | infinity | 0.946 | air | stop |
| 14 | 16.72395 | 2.108 | 1.603 / 65.44 | element 8, asphere |
| 15 | -23.88344 | 1.025 | air | asphere |
| 16 | 42.02299 | 1.001 | 1.883 / 40.76 | element 9 |
| 17 | 5.78192 | 2.684 | 1.43875 / 94.93 | element 10 |
| 18 | -8.62362 | 0.2 | air |  |
| 19 | 8.28735 | 3.366 | 1.43875 / 94.93 | element 11 |
| 20 | -6.28601 | 0.98 | 1.84666 / 23.78 | element 12 |
| 21 | -8.42547 | 1 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 23 | infinity | 4.001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.499661E-03 | -2.7219255E-04 | 1.8434531E-05 | -2.8435061E-07 | -1.0643544E-09 | -7.1264967E-10 | 1.5341078E-11 |
| 2 | 0 | 1.4055821E-03 | -1.99278E-04 | 3.8616484E-06 | 4.9469469E-07 | -1.8386387E-09 | 2.7777953E-10 | 1.0095603E-10 |
| 14 | 0 | 2.0982745E-04 | 0 | -7.7241588E-06 | 0 | 3.2533896E-07 | 0 | -2.9576025E-08 |
| 15 | 0 | 3.0652946E-04 | 0 | -1.9379868E-05 | 0 | 8.2026333E-07 | 0 | -1.9027027E-08 |

| surface | A11 | A12 | A13 | A14 |
|---|---|---|---|---|
| 1 | 3.8327523E-12 | -6.5462697E-13 | -5.2170476E-15 | 3.5259154E-15 |
| 2 | 5.1860189E-12 | 8.5093318E-13 | -1.5275724E-14 | -1.650598E-14 |
| 14 | 0 | -1.0590043E-10 | 0 | 0 |
| 15 | 0 | -5.1944177E-11 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.32 | mm | 0.00928 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
