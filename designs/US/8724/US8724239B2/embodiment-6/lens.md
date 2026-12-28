# Wide-angle lens, 3 elements, 0.91 mm, f/2.82

- lens: US8724239B2/embodiment-6
- source: US8724239B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.91
- f_number: 2.82
- half_field_deg: 48.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd from the patent "Optical lens system for image
taking". It has 3 elements and 6 aspheric surfaces. The focal length is 0.91 mm at f/2.82, with a
half field of 48.5 degrees.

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
- Half field: 48.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.618328 | 0.278 | 1.514 / 56.8 | element 1, asphere |
| 2 | 0.619045 | 0.496 | air | asphere |
| 3 | infinity | -0.016 | air | stop |
| 4 | 0.805924 | 0.658 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.404621 | 0.05 | air | asphere |
| 6 | -10.601055 | 0.24 | 1.64 / 23.3 | element 3, asphere |
| 7 | 0.829271 | 0.5 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.296 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | 1.23639E+00 | -2.79019E+00 | 2.80701E+00 | -8.31577E-01 | -7.47033E-01 |
| 2 | -0.678302 | 2.87232E+00 | 1.65699E+01 | -1.24837E+02 | 4.62525E+02 | 0 |
| 4 | -36.3547 | 6.97424E+00 | -1.14304E+02 | 1.10923E+03 | -5.31099E+03 | 0 |
| 5 | -0.781998 | 2.10549E+00 | -2.44078E+01 | 1.36839E+02 | -3.80096E+02 | 0 |
| 6 | 77.7173 | -1.42938E+00 | -1.93794E+01 | 9.44129E+01 | -3.53991E+02 | -6.28832E+02 |
| 7 | -0.30742 | -2.97834E+00 | 6.04822E+00 | -1.38822E+01 | 1.06431E+01 | 1.1457E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.91 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.17 | mm | 0.00936 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.61 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.19 | mm | 0.00952 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
