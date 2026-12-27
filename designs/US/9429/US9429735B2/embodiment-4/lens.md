# Camera lens, 4 elements, 6.25 mm, f/2.03

- lens: US9429735B2/embodiment-4
- source: US9429735B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.25
- f_number: 2.03
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens system, image capturing
unit and electronic device". It has 4 elements and 6 aspheric surfaces. The focal length is 6.25 mm
at f/2.03, with a half field of 20 degrees.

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
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.228 | air | stop |
| 2 | 4.787 | 2.05 | 1.517 / 64.2 | element 1 |
| 3 | -11.297 | 0.788 | air |  |
| 4 | 20.234 | 1.455 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.084 | 0.408 | air | asphere |
| 6 | 35.188 | 2.241 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.256 | 0.07 | air | asphere |
| 8 | 3.672 | 0.621 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.02 | 1 | air | asphere |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.2 | air |  |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.397 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.874E-02 | 1.594E-03 | -4.7199E-04 | 1.6822E-04 | -1.0114E-04 | 1.7923E-05 |
| 5 | -4.3141 | -1.4583E-02 | -1.2602E-03 | 9.0984E-04 | -3.0858E-04 | 6.3426E-05 | -3.6827E-06 |
| 6 | -1 | -5.7545E-03 | -6.4295E-03 | 1.6472E-03 | 1.6863E-04 | -4.1942E-05 | 1.1189E-06 |
| 7 | -4.0316 | -2.7674E-02 | 4.4232E-03 | -5.4864E-04 | 6.9855E-05 | 4.8881E-06 | -3.382E-07 |
| 8 | -33.965 | -1.768E-02 | -5.4794E-03 | 2.5479E-03 | -3.9164E-04 | 7.8402E-06 | 0 |
| 9 | -4.7844 | -3.9461E-02 | 5.0875E-03 | -5.7708E-04 | 9.6198E-06 | 8.9643E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.25 | mm | 0.025 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.8 | mm | 0.0544 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.89 | mm | 0.0471 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.28 | mm | 0.0182 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.83 | mm | 0.0226 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.71 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.39956). The patent means something else, or the number was misread.
