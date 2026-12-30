# Miniature camera lens, 2 elements, 2.802 mm, f/2.8

- lens: US7948689B2/example-5
- source: US7948689B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.802
- f_number: 2.8
- half_field_deg: 31.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup device, and mobile terminal device". It has 2 elements and 4 aspheric surfaces. The focal
length is 2.802 mm at f/2.8, with a half field of 31.23 degrees.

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
- Half field: 31.235 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | infinity | -0.146 | air |  |
| 3 | 0.882 | 0.703 | 1.58313 / 59.44 | element 1, asphere |
| 4 | 1.566 | 0.455 | air | asphere |
| 5 | -7.263 | 1.299 | 1.58313 / 59.44 | element 2, asphere |
| 6 | -120 | 0.217 | air | asphere |
| 7 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 8 | infinity | 0.113 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -6.63417 | 1.2142E+00 | -3.34087E+00 | 1.09236E+01 | -1.56658E+01 | 1.66957E+00 | 0 | 0 |
| 4 | -14.2284 | 7.89791E-01 | 1.48954E-01 | -8.48512E+00 | 4.05058E+01 | 3.47512E+01 | -1.10443E+02 | -3.72942E+02 |
| 5 | 46.7058 | -1.98725E-01 | -6.02812E-01 | 5.27126E-01 | 7.64355E+00 | -3.15682E+01 | 3.45978E+01 | -2.55967E+00 |
| 6 | -20 | 6.55799E-03 | -1.07522E-01 | 6.09768E-02 | -1.89979E-02 | 1.35559E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.802 | mm | 0.0112 | printed | lens table of Example 5 in text.md |
| ih | image height of the chief ray, magnitude | 31.235 deg | 1.75 | mm | 0.035 | printed | lens table of Example 5 in text.md |
| bf | paraxial image distance from the last surface |  | 0.113 | mm | 0.006 | printed | last thickness of table 5 in text.md |
| f_e1 | focal length of surfaces 3 to 4 |  | 2.511 | mm | 0.01 | printed | table 5 in text.md |
| f_e2 | focal length of surfaces 5 to 6 |  | -13.314 | mm | 0.0533 | printed | table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
