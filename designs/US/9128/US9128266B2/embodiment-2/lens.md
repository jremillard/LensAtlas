# Miniature camera lens, 5 elements, 2.71 mm, f/2.25

- lens: US9128266B2/embodiment-2
- source: US9128266B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.71
- f_number: 2.25
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.71 mm at f/2.25, with a half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop |
| 2 | 1.376 | 0.2 | 1.64 / 23.3 | element 1, asphere |
| 3 | 1.168 | 0.054 | air | asphere |
| 4 | 2.415 | 0.432 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.87 | 0.03 | air | asphere |
| 6 | 2.946 | 0.2 | 1.64 / 23.3 | element 3, asphere |
| 7 | 1.635 | 0.453 | air | asphere |
| 8 | -0.716 | 0.36 | 1.57 / 57 | element 4, asphere |
| 9 | -0.79 | 0.03 | air | asphere |
| 10 | 0.895 | 0.35 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.851 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.746 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.0972 | -1.972E-02 | -3.8022E-01 | -1.2022E+00 | 4.4797E+00 | -5.8941E+00 | 0 | 0 |
| 3 | -3.1534 | 1.371E-02 | -2.751E-02 | -2.1266E+00 | 2.396E+00 | -1.6654E+00 | 0 | 0 |
| 4 | -23.775 | 2.3685E-01 | 1.5137E-01 | -1.4975E+00 | 1.7788E+00 | 1.3747E+00 | -3.0894E+00 | 0 |
| 5 | -14.11 | -1.898E-01 | -2.7747E+00 | 2.7818E+01 | -1.2866E+02 | 3.1989E+02 | -3.8998E+02 | 1.8214E+02 |
| 6 | 0.99425 | -3.2704E-01 | 5.2167E-02 | 2.6119E-01 | -2.2179E+00 | 5.9858E+00 | -5.1797E+00 | 7.3626E-11 |
| 7 | -4.8151 | -1.6263E-01 | 1.9057E-01 | -1.0802E+00 | 2.3959E+00 | -2.2354E+00 | 6.7507E-01 | 1.0513E-09 |
| 8 | -6.4287 | -6.0175E-01 | 1.2319E+00 | -6.8773E+00 | 2.196E+01 | -2.7247E+01 | 1.2703E+01 | -1.1096E+00 |
| 9 | -1.3915 | 4.2602E-01 | -3.9844E+00 | 1.5276E+01 | -3.6801E+01 | 5.3036E+01 | -3.8969E+01 | 1.1166E+01 |
| 10 | -3.7564 | -2.5909E-01 | -3.7683E-01 | 1.1248E+00 | -1.4507E+00 | 1.0799E+00 | -4.483E-01 | 7.8541E-02 |
| 11 | -5.2932 | -3.8193E-02 | -4.7818E-01 | 8.1339E-01 | -7.219E-01 | 3.6496E-01 | -9.9626E-02 | 1.1246E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.71 | mm | 0.0108 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -19.3 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.01 | mm | 0.0161 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.11 | mm | 0.0489 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 17.51 | mm | 0.14 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 18.05 | mm | 0.144 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 18.2548): weak meniscus 5th element (printed 18.05,
  calc 18.25), within sensitivity to the 3-decimal radii.
