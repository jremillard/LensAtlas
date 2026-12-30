# Miniature camera lens, 3 elements, 3.676 mm, f/2.82

- lens: US7196855B2/example-3
- source: US7196855B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.676
- f_number: 2.82
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Corporation from the patent "Image-capturing lens, image-capturing
device and image capturing unit". It has 3 elements and 6 aspheric surfaces. The focal length is
3.676 mm at f/2.82.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.12.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.424 | 1.45 | 1.497 / 56 | element 1, asphere |
| 2 | -2.712 | 0.38 | air | asphere |
| 3 | -1 | 0.84 | 1.583 / 30 | element 2, asphere |
| 4 | -2.768 | 0.12 | air | asphere |
| 5 | 1.128 | 0.82 | 1.497 / 56 | element 3, asphere |
| 6 | 1.693 | 1 | air | asphere |
| 7 | infinity | 0.7 | 1.5488 / 67 |  |
| 8 | infinity | 0.215045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.764631 | -7.26845E-03 | -5.69191E-02 | 7.54296E-02 | -4.47161E-02 | -5.03649E-03 |
| 2 | 1.98965 | 1.79067E-02 | -2.68448E-03 | -6.25013E-02 | 2.87093E-02 | 0 |
| 3 | -4.49258 | -6.42404E-02 | 6.50987E-02 | -6.81812E-02 | -1.4691E-02 | 2.26546E-02 |
| 4 | -0.334513 | 3.51242E-02 | 1.14274E-02 | -2.19831E-03 | -1.88745E-03 | 8.06597E-04 |
| 5 | -3.31732 | 1.4348E-02 | -5.15036E-03 | -4.56345E-05 | -3.96209E-04 | 4.88822E-05 |
| 6 | -0.781942 | -5.53581E-02 | 1.38043E-02 | -5.21437E-03 | 4.71073E-04 | 5.67539E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.676 | mm | 0.0147 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.206 | mm | 0.006 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 0.215045). The
  patent means something else, or the number was misread.
- Field: the patent prints 2Y = 4.24, the diagonal of the image.
