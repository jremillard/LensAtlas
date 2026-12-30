# Camera lens, 4 elements, 1 mm, f/5.6

- lens: US6724547B2/example-1
- source: US6724547B2
- example: Example 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 24.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Single-focus lens". It has 4 elements
and 3 aspheric surfaces. The focal length is 1 mm at f/5.6, with a half field of 24.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.9178 | 0.18816 | 1.9068 / 21.2 | element 1, asphere |
| 2 | -0.502 | 0.18946 | air | asphere |
| 3 | -0.4312 | 0.08624 | 1.84666 / 23.8 | element 2 |
| 4 | 0.8332 | 0.00928 | air |  |
| 5 | 1.4917 | 0.32928 | 1.75512 / 45.6 | element 3 |
| 6 | -0.4 | 1.14785 | air | asphere |
| 7 | infinity | 0.0784 | 1.5168 / 64.2 | element 4 |
| 8 | infinity | 0.0002498112 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.6365 | -1.5092E+00 | -1.0942E+01 | 1.8624E+02 | -1.4756E+03 |
| 2 | -9.0362 | -7.7547E+00 | 7.2177E+01 | -2.5481E+02 | 9.1476E+02 |
| 6 | -2.8329 | -5.1685E+00 | 9.8121E+00 | -3.1364E+01 | -8.6743E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are divided by the focal length, as in the patent.
- The K of the patent is 1 for a sphere (its equation has 1 - K C² h²). The table here gives K - 1.
- The text puts the stop between the first and second lens without its place.
- The table was read by an AI from the text of the patent and traced before it was taken.
