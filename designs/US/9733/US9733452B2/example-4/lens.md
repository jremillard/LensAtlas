# Miniature camera lens, 3 elements, 1.301 mm, f/2

- lens: US9733452B2/example-4
- source: US9733452B2
- example: Example 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.301
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens system with a
wide field of view". It has 3 elements and 6 aspheric surfaces. The focal length is 1.301 mm at f/2,
with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- F-number 2 (focal length divided by entrance pupil diameter).
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 0.005 | air | stop |
| 3 | 1.484 | 0.545 | 1.535 / 56.000 | element 1, asphere |
| 4 | -0.708 | 0.202 | air | asphere |
| 5 | -0.272 | 0.255 | 1.634 / 23.900 | element 2, asphere |
| 6 | -0.466 | 0.028 | air | asphere |
| 7 | 0.606 | 0.25 | 1.535 / 56.000 | element 3, asphere |
| 8 | 0.800 | 0.192 | air | asphere |
| 9 | infinity | 0.145 | 1.517 / 64.167 | filter or cover glass |
| 10 | infinity | 0.13 | air |  |
| 11 | infinity | 0.4 | 1.517 / 64.167 | filter or cover glass |
| 12 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 6.5487 | -5.2641E-01 | -1.1052E+01 | 1.011E+01 | 3.3874E+03 | -5.7513E+04 | 3.3002E+05 |
| 4 | 0.61435 | 1.964E-02 | -1.6051E+01 | 1.9842E+02 | -1.4539E+03 | 7.9893E+03 | -2.7785E+04 |
| 5 | -1.2102 | 1.042E+00 | -2.5773E+01 | 3.6952E+02 | -1.3328E+03 | -1.764E+03 | 1.9603E+04 |
| 6 | -0.479 | 3.3289E-01 | 5.5854E+00 | 1.0169E+01 | 1.6981E+01 | -2.0376E+02 | 1.4379E+02 |
| 7 | -6.295 | 1.3469E-01 | -1.2621E+00 | 2.7533E+00 | -4.7837E+00 | 8.0219E+00 | -1.2976E+01 |
| 8 | -1.5064 | -7.9997E-01 | 1.146E+00 | -1.1665E+00 | 5.1415E-01 | -6.2778E-01 | 7.4473E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.301 | mm | 0.0052 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 1.7 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Unclear: off the axis the rays do not meet although the values agree with the text of the patent.
  At least two aspheric terms must be misprinted; it is not settled which. The page image is needed.
