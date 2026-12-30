# Miniature camera lens, 2 elements, 3.02 mm, f/2.88

- lens: US7948689B2/example-11
- source: US7948689B2
- example: Example 11, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.02
- f_number: 2.88
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup device, and mobile terminal device". It has 2 elements and 4 aspheric surfaces. The focal
length is 3.02 mm at f/2.88, with a half field of 30.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.205 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | infinity | -0.135 | air |  |
| 3 | 0.9322 | 0.729 | 1.58313 / 59.44 | element 1, asphere |
| 4 | 1.7093 | 0.54 | air | asphere |
| 5 | -5.722 | 1.13 | 1.58313 / 59.44 | element 2, asphere |
| 6 | infinity | 0.1 | air | asphere |
| 7 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 8 | infinity | 0.192 | air |  |
| 9 | infinity | 0.5 | 1.4714 / 65.19 |  |
| 10 | infinity | 0.005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -7.4565 | 1.2453E+00 | -4.4763E+00 | 1.8721E+01 | -3.4537E+01 | -6.4973E+01 | 3.9828E+02 | -4.8977E+02 |
| 4 | 0.2015 | 2.607E-01 | -1.0727E+00 | 1.5985E+01 | -5.8688E+01 | -4.6661E+01 | 8.7518E+02 | -1.5167E+03 |
| 5 | 3.4614 | -3.5777E-01 | 1.9523E+00 | -3.2217E+01 | 2.1413E+02 | -6.3307E+02 | 2.9145E-02 | 2.799E+03 |
| 6 | 50 | -6.9118E-02 | -7.4214E-02 | 7.6844E-02 | -3.7593E-02 | -9.5782E-03 | 1.0335E-02 | 2.2351E-03 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | -6.411E+03 | 4.313E+03 |
| 6 | -3.1299E-03 | 4.9801E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | lens table of Example 11 in text.md |
| bf | paraxial image distance from the last surface |  | 0.005 | mm | 0.0597 | printed | last thickness of table 11 in text.md |
| f_e1 | focal length of surfaces 3 to 4 |  | 2.613 | mm | 0.0105 | printed | table 11 in text.md |
| f_e2 | focal length of surfaces 5 to 6 |  | -9.813 | mm | 0.0393 | printed | table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- As printed, the lens is sharp only near the axis: 0.004 mm at 12 degrees, 0.05 mm at 18 degrees.
  A14 of surface 5 is printed 2.91450e-002, much smaller than its neighbors, but no single change
  puts the lens right.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
