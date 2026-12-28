# Infrared lens, 4 elements, 3.2 mm, f/2.05

- lens: US10466442B2/embodiment-6
- source: US10466442B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.2
- f_number: 2.05
- half_field_deg: 10.8
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, projection device,
detecting module and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 3.2 mm at f/2.05, with a half field of 10.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 550 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.015 | air | stop |
| 2 | infinity | 0.22 | 1.451 / 67.8 |  |
| 3 | infinity | 0.015 | air |  |
| 4 | infinity | 0.26 | 1.508 / 64.2 |  |
| 5 | infinity | 0.08 | air |  |
| 6 | 1.057 | 0.959 | 1.508 / 64.2 | element 1, asphere |
| 7 | -0.899 | 0.092 | air | asphere |
| 8 | -0.595 | 0.25 | 1.641 / 19.5 | element 2, asphere |
| 9 | 1.899 | 0.289 | air | asphere |
| 10 | 0.447 | 0.254 | 1.641 / 19.5 | element 3, asphere |
| 11 | 0.484 | 1.225 | air | asphere |
| 12 | 1.385 | 0.467 | 1.617 / 23.5 | element 4, asphere |
| 13 | 27.778 | 0.164 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -0.74337 | 5.3645E-02 | -1.9354E-02 | 5.2018E-02 | -1.6548E-02 | -4.6194E-02 |
| 7 | -13.111 | 3.8447E-01 | -6.5176E-01 | 1.9346E+00 | -2.9764E+00 | 1.4178E+00 |
| 8 | -7.9561 | 8.3547E-01 | -1.2477E+00 | 2.4527E+00 | -2.2312E+00 | 3.9369E-01 |
| 9 | 7.6241 | -1.5941E-01 | 3.7002E+00 | -1.2923E+01 | 2.5889E+01 | -8.6761E+00 |
| 10 | -2.0558 | -4.7383E-01 | -3.0976E-01 | -6.0844E+00 | 2.1534E+01 | -2.0674E+01 |
| 11 | -1.498 | -9.1475E-01 | -2.1505E+00 | 7.116E+00 | -7.1354E+00 | 8.0075E-01 |
| 12 | 1.7316 | 5.656E-02 | 2.935E-01 | -8.2575E-01 | 1.1798E+00 | -4.9762E-01 |
| 13 | 90 | 2.3897E-01 | 4.7576E-01 | 8.5994E-01 | -5.0063E+00 | 9.7177E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.14 | mm | 0.00912 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -0.68 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
