# Zoom lens, 17 elements, 38.111 mm, f/3.97

- lens: US7492525B2/example-1
- source: US7492525B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38.111
- f_number: 3.97
- half_field_deg: 5.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera apparatus and portable
information terminal apparatus". It has 17 elements and 5 aspheric surfaces. The focal length is
38.111 mm at f/3.97, with a half field of 5.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.247 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.041 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 19.038 | 3.311 | 1.48749 / 70.4 | element 2 |
| 3 | -141.582 | 0.1 | air |  |
| 4 | 20.219 | 2.14 | 1.8042 / 46.5 | element 3 |
| 5 | 174.024 | 12.581 | air |  |
| 6 | -28.196 | 0.04 | 1.5194 / 52.1 | element 4, asphere |
| 7 | -38.55 | 0.8 | 1.762 / 40.3 | element 5 |
| 8 | 6.61 | 1.799 | air |  |
| 9 | -14.056 | 0.8 | 1.48749 / 70.4 | element 6 |
| 10 | 8.564 | 1.702 | 1.84666 / 23.8 | element 7 |
| 11 | 54.745 | 1.051 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 9.741 | 0.04 | 1.5194 / 52.1 | element 8, asphere |
| 14 | 9.797 | 1.148 | 1.58913 / 61.3 | element 9 |
| 15 | 14.533 | 1.01 | air |  |
| 16 | 7.868 | 0.08 | 1.5194 / 52.1 | element 10, asphere |
| 17 | 8.385 | 2.889 | 1.48749 / 70.4 | element 11 |
| 18 | -28.071 | 0.1 | air |  |
| 19 | 19.185 | 0.04 | 1.5194 / 52.1 | element 12, asphere |
| 20 | 27.029 | 1.733 | 1.58913 / 61.3 | element 13 |
| 21 | -27.646 | 0.1 | air |  |
| 22 | 17.156 | 1.285 | 1.6727 / 32.2 | element 14 |
| 23 | 35.334 | 0.8 | 1.84666 / 23.8 | element 15 |
| 24 | 5.477 | 11.253 | air |  |
| 25 | 10.73 | 1.988 | 1.48749 / 70.4 | element 16 |
| 26 | -56.429 | 0.04 | 1.5194 / 52.1 | element 17 |
| 27 | -81.532 | 1.744 | air | asphere |
| 28 | infinity | 0.927 | 1.54892 / 69.3 |  |
| 29 | infinity | 0.8 | air |  |
| 30 | infinity | 0.5 | 1.5 / 64 |  |
| 31 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.47529E-04 | -3.50886E-06 | 7.03335E-08 | -7.84536E-10 |
| 13 | -2.94642 | 2.55415E-04 | -8.63166E-06 | 7.23626E-07 | -3.09544E-08 |
| 16 | -1.03315 | 2.1161E-05 | 3.63732E-06 | -1.37529E-07 | 9.73975E-10 |
| 19 | -12.59912 | -1.5188E-04 | -7.71E-06 | 1.89496E-07 | 1.91522E-10 |
| 27 | 0 | -1.21598E-04 | -2.05635E-06 | 5.32282E-08 | 6.57147E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38.111 | mm | 0.152 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 0.99 | mm | 0.0191 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07492525-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
