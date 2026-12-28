# Wide-angle lens, 5 elements, 1.34 mm, f/2.05

- lens: US9335514B2/embodiment-4
- source: US9335514B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.34
- f_number: 2.05
- half_field_deg: 48.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 1.34 mm at f/2.05, with a half field of 48.7 degrees.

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
- Half field: 48.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.005 | 0.378 | 1.634 / 23.8 | element 1, asphere |
| 2 | 0.573 | 0.381 | air | asphere |
| 3 | infinity | -0.022 | air | stop |
| 4 | 1.541 | 0.398 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.623 | 0.071 | air | asphere |
| 6 | -5.964 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.258 | 0.047 | air | asphere |
| 8 | -3.947 | 0.474 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.528 | 0.03 | air | asphere |
| 10 | 0.828 | 0.3 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.499 | 0.35 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.05 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.73534 | 1.354E-01 | -1.5628E-01 | 1.4904E+00 | -5.8527E+00 | 1.091E+01 | -6.6247E+00 | 1.2368E-02 |
| 2 | -8.6362 | 5.4854E+00 | -2.2658E+01 | 1.0684E+02 | -2.183E+02 | 5.7669E+02 | -5.3064E-06 | 8.0049E-08 |
| 4 | -10.226 | 1.5556E-01 | -6.4947E+00 | 4.6677E+01 | -3.2981E+02 | -5.8951E-06 | -5.3058E-06 | -3.538E-07 |
| 5 | 11.221 | -2.7135E+00 | 4.8651E+00 | -2.5903E-01 | -2.866E+01 | -3.6477E-06 | -5.0071E-06 | -3.5265E-07 |
| 6 | 0.28401 | -4.3874E+00 | 1.1214E+01 | -2.0543E+01 | 8.6116E+01 | -1.7337E+02 | -5.0624E-06 | -3.6231E-07 |
| 7 | -34.716 | -1.357E+00 | 4.229E+00 | -6.7035E+00 | 1.9774E+00 | 4.4428E+00 | 3.3413E-06 | 1.2808E-05 |
| 8 | -73.157 | 5.2842E-01 | -3.0216E+00 | 1.8008E+01 | -5.9469E+01 | 1.0583E+02 | -7.8205E+01 | 2.1806E+00 |
| 9 | -1.6811 | -1.4406E-01 | 3.0819E-01 | 1.8359E+00 | -9.212E-01 | 5.7421E+00 | -1.7221E+00 | -1.1805E+01 |
| 10 | -0.78354 | -1.5398E+00 | 2.7935E+00 | -3.0159E+00 | -7.0704E-01 | 5.0966E+00 | -4.4663E+00 | 1.254E+00 |
| 11 | -3.5596 | -9.1077E-01 | 2.3658E+00 | -4.1661E+00 | 4.4397E+00 | -2.8773E+00 | 1.0651E+00 | -1.7586E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.34 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.18 | mm | 0.0254 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.55 | mm | 0.0204 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.07 | mm | 0.00856 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.44 | mm | 0.0275 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
