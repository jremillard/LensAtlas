# Miniature camera lens, 2 elements, 2.798 mm, f/2.8

- lens: US7948689B2/example-8
- source: US7948689B2
- example: Example 8, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.798
- f_number: 2.8
- half_field_deg: 31.33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup device, and mobile terminal device". It has 2 elements and 4 aspheric surfaces. The focal
length is 2.798 mm at f/2.8, with a half field of 31.33 degrees.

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
- Half field: 31.327 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop |
| 2 | infinity | -0.156 | air |  |
| 3 | 0.973 | 0.639 | 1.772 / 50 | element 1, asphere |
| 4 | 1.298 | 0.46 | air | asphere |
| 5 | -18.96 | 1.496 | 1.5934 / 68.3 | element 2, asphere |
| 6 | -22.991 | 0.142 | air | asphere |
| 7 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 8 | infinity | 0.134 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -15.8329 | 2.00148E+00 | -9.41507E+00 | 3.73455E+01 | -8.33571E+01 | 7.83385E+01 | 0 | 0 |
| 4 | -0.9409 | 3.23257E-01 | 3.30128E-01 | 3.30171E+00 | -1.39358E+01 | 2.39121E+01 | 1.47168E+02 | -3.06189E+02 |
| 5 | -25.6874 | -1.27668E-01 | -7.15978E-01 | 3.29922E+00 | -8.4811E+00 | 7.63709E+00 | 0 | 0 |
| 6 | -13.0857 | -1.10238E-02 | -1.6336E-02 | -1.23515E-03 | -3.5397E-03 | 1.06341E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.798 | mm | 0.0112 | printed | lens table of Example 8 in text.md |
| ih | image height of the chief ray, magnitude | 31.327 deg | 1.75 | mm | 0.035 | printed | lens table of Example 8 in text.md |
| bf | paraxial image distance from the last surface |  | 0.134 | mm | 0.006 | printed | last thickness of table 8 in text.md |
| f_e1 | focal length of surfaces 3 to 4 |  | 2.710 | mm | 0.0108 | printed | table 8 in text.md |
| f_e2 | focal length of surfaces 5 to 6 |  | -211.433 | mm | 0.846 | printed | table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed back focus of 0.632 (plates counted as air) and the printed total length 3.226 agree
  with each other, but the printed spaces add up to 0.606. The spaces fit the calculated image
  place, so they are kept.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
