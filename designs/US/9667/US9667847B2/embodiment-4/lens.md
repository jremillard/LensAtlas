# Miniature camera lens, 4 elements, 4.63 mm, f/2.45

- lens: US9667847B2/embodiment-4
- source: US9667847B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.63
- f_number: 2.45
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging device and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 4.63 mm at f/2.45, with a half field of 14.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 500 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.226 | 0.792 | 1.528 / 55.7 | element 1, asphere |
| 2 | -2.983 | -0.094 | air | asphere |
| 3 | infinity | 0.144 | air | stop |
| 4 | -5.773 | 0.245 | 1.621 / 23.5 | element 2, asphere |
| 5 | 1.909 | 1.534 | air | asphere |
| 6 | -1.935 | 0.264 | 1.621 / 23.5 | element 3, asphere |
| 7 | -1.371 | 0.108 | air | asphere |
| 8 | -1.032 | 0.28 | 1.537 / 55.9 | element 4, asphere |
| 9 | -2.814 | 0.3 | air | asphere |
| 10 | infinity | 0.21 | 1.51 / 64.2 |  |
| 11 | infinity | 0.397 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.5966 | 1.5492E-01 | 2.4771E-03 | -1.2269E-01 | 1.9472E-01 | -1.3417E-01 | -6.9573E-03 |
| 2 | -9.5597 | 5.4362E-03 | 1.8445E-01 | -7.9785E-01 | 1.5064E+00 | -1.4618E+00 | 5.4389E-01 |
| 4 | -2.7666 | -5.3978E-03 | 2.3117E-01 | -3.5751E-01 | 2.3256E-01 | 2.2943E-01 | -2.5071E-01 |
| 5 | 0.46687 | 3.816E-02 | -1.3371E-01 | 2.5251E+00 | -8.6018E+00 | 1.4716E+01 | -9.2552E+00 |
| 6 | -0.073951 | -2.281E-01 | -5.8678E-01 | 1.6355E+00 | -3.3696E+00 | 2.1236E+00 | 5.1696E-01 |
| 7 | -11.086 | 2.8265E-02 | 3.1954E-01 | -3.2852E+00 | 5.7597E+00 | -5.0493E+00 | 1.9943E+00 |
| 8 | 0.049691 | 1.3334E+00 | -1.7078E+00 | -5.0566E-01 | 3.464E+00 | -4.4868E+00 | 2.1571E+00 |
| 9 | -1.1926 | 2.9096E-01 | -6.0678E-01 | 3.4988E-01 | -1.5106E-01 | 3.4182E-02 | -2.4459E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.76 | mm | 0.0141 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.28 | mm | 0.0182 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.43 | mm | 0.0514 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.21 | mm | 0.0257 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.83 | mm | 0.00732 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.849663). The patent means something else, or the number was misread.
