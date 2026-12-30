# Comparison example, pickup lens for a small camera, 4 elements, 3.832 mm, f/2.8

- lens: US7009783B2/table-3
- source: US7009783B2
- example: Table 3 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.832
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Milestone Co., Ltd. from the patent "Pickup lens". It has 4 elements and 6 aspheric
surfaces. The focal length is 3.832 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.249.
- Image plane: the last thickness is the paraxial focus. The table prints a distance of 1.00 mm
  behind the cover glass.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.25 | 0.9 | 1.53 / 56 | element 1, asphere |
| 2 | -3.4 | 1.25 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | infinity | 0.07 | air |  |
| 5 | 1.821 | 0.85 | 1.53 / 56 | element 2, asphere |
| 6 | -5.661 | 0.3 | air | asphere |
| 7 | -1.58 | 0.7 | 1.583 / 30 | element 3, asphere |
| 8 | 2.647 | 0.04 | air |  |
| 9 | 2.647 | 1.7 | 1.53 / 56 | element 4 |
| 10 | -2.051 | 1.3958 | air | asphere |
| 11 | infinity | 1 | 1.523 | cover glass |
| 12 | infinity | 1.327323 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.2277 | 1.506E-02 | -1.981E-03 | -9.393E-04 | 2.354E-04 |
| 2 | 0 | -4.867E-04 | -3.141E-03 | 5.42E-04 | -2.214E-07 |
| 5 | 0 | -1.278E-02 | 9.956E-04 | -4.357E-03 | 2.534E-03 |
| 6 | 0 | -9.681E-03 | -3.167E-03 | -4.366E-03 | 2.074E-03 |
| 7 | 0 | 2.74E-02 | 1.96E-02 | -1.08E-02 | 6.145E-03 |
| 10 | -0.2896 | 2.136E-02 | 1.2E-02 | -2.574E-03 | 9.287E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.832 | mm | 0.0153 | printed | Table 3 in text.md |
| bf | image from the cover glass |  | 1 | mm | 0.34 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the last row of aspheric coefficients beside surface 9. Used here: they belong to
  surface 10. Then the light on the axis is sharp in all four tables (0.02 to 0.05 mm along the axis
  instead of 0.2 to 0.6 mm).
- Tables 3 and 4 are comparison examples; they have the same lenses as table 2, only the first lens
  is bent more or less. The table keeps the distance of 1.00 mm, but the focus is not there.
- The table was read by an AI from the text of the patent and traced before it was taken.
