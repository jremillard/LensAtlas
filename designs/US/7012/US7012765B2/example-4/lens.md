# Camera lens, 4 elements, 4.65 mm, f/2.88

- lens: US7012765B2/example-4
- source: US7012765B2
- example: Example 4, table 4 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 2.88
- half_field_deg: 31.15
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens and image pickup
device". It has 4 elements and 8 aspheric surfaces. The focal length is 4.65 mm at f/2.88, with a
half field of 31.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.15 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.825 | 1.32 | 1.525 / 56.5 | element 1, asphere |
| 2 | -1.993 | 0.55 | air | asphere |
| 3 | -1.22 | 0.68 | 1.583 / 30 | element 2, asphere |
| 4 | -16.083 | 0.15 | air | asphere |
| 5 | -20.553 | 1.4 | 1.525 / 56.5 | element 3, asphere |
| 6 | -1.538 | 0.15 | air | asphere |
| 7 | 3.124 | 0.75 | 1.583 / 30 | element 4, asphere |
| 8 | 1.897 | 1.05 | air | asphere |
| 9 | infinity | 0.47 | 1.5488 / 67 | plate |
| 10 | infinity | 0.2 | air |  |
| 11 | infinity | 0.3 | 1.51633 / 64.1 | plate |
| 12 | infinity | 0.7598939 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -100 | 2.65868E-02 | -4.86628E-02 | 0 | 0 | 0 |
| 2 | 0.515673 | -1.7109E-02 | 1.55738E-03 | -3.14882E-03 | 0 | 0 |
| 3 | -0.723406 | -6.54775E-04 | 7.92681E-03 | 2.90611E-03 | 0 | 0 |
| 4 | 59.569 | -2.51279E-03 | -1.65511E-04 | 0 | 0 | 0 |
| 5 | 50.5657 | 1.0208E-03 | 2.78159E-04 | 2.73319E-04 | 0 | 0 |
| 6 | -3.26915 | -4.41255E-02 | 1.77371E-02 | -3.84091E-03 | 7.22174E-04 | -5.28995E-05 |
| 7 | -0.574369 | -4.08524E-02 | 6.31477E-03 | -8.78856E-04 | 4.15237E-05 | -1.79587E-06 |
| 8 | -5.42493 | -2.60921E-02 | 4.25295E-03 | -5.52348E-04 | 2.50787E-05 | -1.85705E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | Example 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
