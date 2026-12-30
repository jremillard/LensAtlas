# Projection lens, 17 elements, -12.4 mm, f/2

- lens: US9041848B2/example-3
- source: US9041848B2
- example: Example 3, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -12.4
- f_number: 2
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon from the patent "Imaging optical system, and projection-type image
display apparatus and image pickup apparatus using the same". It has 17 elements with 2 aspheric
surfaces. The focal length is -12.4 mm at f/2, with a half field of 37.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 22. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.948 | 4.85 | 1.693 / 53.2 | asphere |
| 2 | 7.01 | 3.3 | air | asphere |
| 3 | 13.156 | 2.21 | 1.805 / 25.4 |  |
| 4 | 24.194 | 1.38 | air |  |
| 5 | -227.645 | 6 | 1.688 / 31.0 |  |
| 6 | 10.261 | 4.33 | 1.788 / 47.3 |  |
| 7 | -18.411 | 9.56 | air |  |
| 8 | -11.847 | 1.48 | 1.805 / 25.4 |  |
| 9 | 708.273 | 1.9 | air |  |
| 10 | -22.312 | 3.73 | 1.772 / 49.5 |  |
| 11 | -12.013 | 0.5 | air |  |
| 12 | -81.905 | 3.83 | 1.772 / 49.5 |  |
| 13 | -22.103 | 0.5 | air |  |
| 14 | 55.88 | 3.97 | 1.696 / 55.5 |  |
| 15 | -69.76 | 35.78 | air |  |
| 16 | -13.289 | 7 | 1.772 / 49.5 |  |
| 17 | -19.179 | 1.23 | air |  |
| 18 | -67.392 | 5.14 | 1.696 / 55.5 |  |
| 19 | -29.305 | 0.5 | air |  |
| 20 | 26.402 | 6.13 | 1.834 / 42.7 |  |
| 21 | 78.428 | 28.29 | air |  |
| 22 | -12.813 | 4.78 | 1.805 / 25.4 |  |
| 23 | 107.016 | 0.85 | air |  |
| 24 | -53.535 | 3.24 | 1.805 / 25.4 |  |
| 25 | 29.655 | 7.8 | 1.487 / 70.2 |  |
| 26 | -9.547 | 1.1 | 1.755 / 27.5 |  |
| 27 | -17.122 | 0.5 | air |  |
| 28 | -80.069 | 4.88 | 1.595 / 67.7 |  |
| 29 | -17.861 | 2.49 | air |  |
| 30 | 46.209 | 3.72 | 1.808 / 22.7 |  |
| 31 | -148.016 | 1.5 | air |  |
| 32 | infinity | 31.74 | 1.516 / 64.1 | plane plate |
| 33 | infinity | 7.5 | 1.516 / 64.1 | plane plate |
| 34 | infinity | 19.5 | 1.805 / 25.4 | plane plate |
| 35 | infinity | 7.581435 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -5.609 | 3.441E-05 | -3.798E-07 | 9.898E-10 | -6.188E-12 | 1.01E-14 |
| 2 | -0.4544 | 8.402E-05 | -1.196E-07 | -1.241E-08 | 4.265E-10 | -9.531E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -12.4 | mm | 0.124 | printed | Numerical Example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image circle has a diameter of 18.8. The lens makes an image of the display between its two
  parts, so the focal length is negative.
- The display distance is not printed; the paraxial image distance behind the last prism is used.
- Stop: the text does not give its place. It is chosen by ray tracing: with the stop at this surface
  the picture is sharp over the whole field.
- The table was read by an AI from the text of the patent and traced before it was taken.
