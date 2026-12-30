# Camera lens, 2 elements, 2.13 mm, f/2.88

- lens: US7075728B2/example-1
- source: US7075728B2
- example: Example 1, table 3 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.13
- f_number: 2.88
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image-capturing lens and image-
capturing apparatus". It has 2 elements and 4 aspheric surfaces. The focal length is 2.13 mm at
f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.433 | 1.1 | 1.53175 / 56 | element 1, asphere |
| 2 | -0.774 | 0.59 | air | asphere |
| 3 | -0.347 | 0.5 | 1.583 / 30 | element 2, asphere |
| 4 | -0.568 | 0.3 | air | asphere |
| 5 | infinity | 0.3 | 1.51633 / 64.1 | plate |
| 6 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 46.038 | -4.8474E-01 | 2.0762E+00 | -3.8357E+01 | 2.1366E+02 | -5.4562E+02 |
| 2 | -0.21811 | 1.856E-01 | -6.8246E-01 | 1.5545E+00 | -2.0374E+00 | 9.6937E-01 |
| 3 | -0.85731 | 1.2186E+00 | -1.3296E+00 | 6.3495E+00 | -1.404E+01 | 1.234E+01 |
| 4 | -0.9295 | 4.9761E-01 | -2.3614E-01 | 6.6119E-01 | -7.9489E-01 | 3.276E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.13 | mm | 0.00852 | printed | Example 1, table 3 in text.md |
| bf | paraxial focus from the last surface |  | 0.41 | mm | 0.012 | printed | Example 1, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
