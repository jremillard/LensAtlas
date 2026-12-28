# Wide-angle lens, 11 elements, 7.216 mm, f/4.12

- lens: US12443007B2/example-2
- source: US12443007B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.216
- f_number: 4.12
- half_field_deg: 65.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements and 6 aspheric surfaces. The focal length is 7.216 mm at f/4.12, with a half field
of 65.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.49041 | 1 | 1.883 / 39.22 | element 1 |
| 2 | 14.54722 | 2 | air |  |
| 3 | 36.50742 | 1.945 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 10.52919 | 5.235 | air | asphere |
| 5 | 73.85866 | 1.134 | 1.497 / 81.61 | element 3 |
| 6 | 9.21745 | 6.143 | air |  |
| 7 | -122.2347 | 2 | 1.68948 / 31.02 | element 4, asphere |
| 8 | -24.05731 | 1.576 | air | asphere |
| 9 | 195.80335 | 5.222 | 1.51742 / 52.43 | element 5 |
| 10 | 40.62545 | 3.386 | 1.48749 / 70.44 | element 6 |
| 11 | -13.89337 | 2.349 | air |  |
| 12 | infinity | 6.502 | air | stop |
| 13 | 42.71303 | 1 | 1.883 / 39.22 | element 7 |
| 14 | 10.75653 | 2.258 | 1.66382 / 27.35 | element 8 |
| 15 | 29.2968 | 0.1 | air |  |
| 16 | 15.64951 | 5.042 | 1.4971 / 81.56 | element 9, asphere |
| 17 | -19.77003 | 0.1 | air | asphere |
| 18 | 26.02045 | 1 | 1.92119 / 23.96 | element 10 |
| 19 | 10.03141 | 6.914 | 1.497 / 81.61 | element 11 |
| 20 | -29.63771 | 9.6 | air |  |
| 21 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 22 | infinity | 1.959 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 3.4999385E-04 | -1.6332783E-05 | -1.6293508E-06 | 4.0132127E-08 | 9.9620257E-09 | -4.4870263E-11 | -3.7960007E-11 |
| 4 | 0 | 2.112037E-04 | -3.8399732E-06 | -2.8835012E-06 | 2.0985657E-07 | -4.4572765E-08 | -5.8327904E-10 | 4.5506265E-10 |
| 7 | 0 | -2.4268811E-04 | 0 | 1.5804157E-06 | 0 | 1.4223401E-08 | 0 | -5.2479914E-12 |
| 8 | 0 | -1.3781249E-04 | 0 | 1.2978156E-06 | 0 | 4.0911732E-09 | 0 | 9.4452392E-12 |
| 16 | 0 | 2.4906463E-05 | 0 | -2.7274631E-07 | 0 | -4.7723308E-10 | 0 | -2.8411922E-11 |
| 17 | 0 | 1.1732583E-04 | 0 | -5.0927337E-07 | 0 | 4.1065031E-09 | 0 | -8.5318413E-11 |

| surface | A11 | A12 |
|---|---|---|
| 3 | 9.1164279E-13 | 4.7878588E-14 |
| 4 | 7.6928615E-12 | -1.5083997E-12 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 16 | 0 | 0 |
| 17 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.216 | mm | 0.0289 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.438 | mm | 0.0538 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
