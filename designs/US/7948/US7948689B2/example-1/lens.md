# Miniature camera lens, 2 elements, 2.831 mm, f/2.88

- lens: US7948689B2/example-1
- source: US7948689B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.831
- f_number: 2.88
- half_field_deg: 31.27
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup device, and mobile terminal device". It has 2 elements and 4 aspheric surfaces. The focal
length is 2.831 mm at f/2.88, with a half field of 31.27 degrees.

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
- Half field: 31.272 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | infinity | -0.155 | air |  |
| 3 | 0.89 | 0.699 | 1.5934 / 68.3 | element 1, asphere |
| 4 | 1.625 | 0.479 | air | asphere |
| 5 | -7.04 | 1.521 | 1.772 / 50 | element 2, asphere |
| 6 | -255.038 | 0.127 | air | asphere |
| 7 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 8 | infinity | 0.143 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -12.2504 | 2.06948E+00 | -9.2563E+00 | 3.68934E+01 | -8.36135E+01 | 8.05948E+01 | 0 | 0 |
| 4 | -0.214911 | 3.56805E-01 | -5.99638E-01 | 1.25959E+01 | -5.2558E+01 | 8.86807E+01 | 1.4718E+02 | -3.19748E+02 |
| 5 | -28.8113 | -1.68021E-01 | -5.16072E-01 | 2.20815E+00 | -6.18519E+00 | 6.22644E+00 | 0 | 0 |
| 6 | 22.2142 | -1.00307E-02 | -3.73346E-02 | 1.43413E-02 | -7.17488E-03 | 1.62327E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.831 | mm | 0.0113 | printed | lens table of Example 1 in text.md |
| ih | image height of the chief ray, magnitude | 31.272 deg | 1.75 | mm | 0.035 | printed | lens table of Example 1 in text.md |
| bf | paraxial image distance from the last surface |  | 0.143 | mm | 0.006 | printed | last thickness of table 1 in text.md |
| f_e1 | focal length of surfaces 3 to 4 |  | 2.445 | mm | 0.00978 | printed | table 1 in text.md |
| f_e2 | focal length of surfaces 5 to 6 |  | -9.404 | mm | 0.0376 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
