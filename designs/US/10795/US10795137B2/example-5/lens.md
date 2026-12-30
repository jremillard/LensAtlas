# Projection lens for a pocket projector, 7.67 mm, f/1.7

- lens: US10795137B2/example-5
- source: US10795137B2
- example: Fifth example, tables 13 to 15 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.67
- f_number: 1.7
- wavelength_um: 0.5876
- reading: AI

## Description

Small wide-angle projection lens, telecentric toward the display. By YOUNG OPTICS INC., from the
patent "Image-space telecentric lens". The glass and plastic lenses in front of the stop have
negative power together, the group behind it positive power with a cemented triplet next to the
stop. The image of the display is thrown 1.1 times as far as it is wide. The table goes from the
screen to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.2.
- Image plane: calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.12 | 2.17 | 1.525 / 56.3 | element 1, asphere |
| 2 | 3.23 | 8.62 | air | asphere |
| 3 | -8.2 | 5.49 | 1.525 / 56.3 | element 2, asphere |
| 4 | -13.13 | 0.1 | air | asphere |
| 5 | 10.88 | 3.46 | 1.8 / 42.2 | element 3 |
| 6 | 51.75 | 5.82 | air |  |
| 7 | infinity | 2.31 | air | stop |
| 8 | -11.85 | 4.19 | 1.497 / 81.5 | element 4 |
| 9 | -4.9 | 1.2 | 1.921 / 24 | cemented, element 5 |
| 10 | -7.82 | 0.1 | air |  |
| 11 | -16.12 | 4.61 | 1.525 / 56.3 | element 6, asphere |
| 12 | -12.03 | 0.1 | air | asphere |
| 13 | 30.8 | 5.43 | 1.497 / 81.5 | element 7 |
| 14 | -13.36 | 9.665 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.712 | -9.09E-04 | 5.94E-06 | -3.09E-08 | -4.78E-11 | 2.43E-13 |
| 2 | -1.56 | 1.27E-03 | -3.04E-05 | 6.46E-07 | -5.25E-09 | -1.87E-11 |
| 3 | 0 | 4.52E-04 | 9.81E-07 | 6.64E-09 | 5.36E-10 | 0 |
| 4 | 0 | 1.86E-04 | 1.85E-07 | -1.97E-09 | 1.95E-10 | 0 |
| 11 | 0 | -3.66E-04 | -6.92E-07 | 1.29E-07 | 8.91E-10 | 0 |
| 12 | 0 | -2.99E-05 | 1.01E-06 | 1.71E-08 | 4.93E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 7.67 | mm | 0.03 | printed | Fifth example, tables 13 to 15 in text.md |
| TT | length from surface 1 to surface 14 |  | 43.6 | mm | 0.02 | printed | Fifth example, tables 13 to 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last number of the table, 0.82, is only the space to the next part, which the patent does not
  list (a prism or a cover glass, it seems). The image plane is calculated for air.
- The largest image height is printed as H = 5.2. The lens reaches it at 33.9 degrees from the axis;
  this half field is calculated, not printed.
- Beams with 80 percent of the aperture at 0, 10, 20 and 33.9 degrees meet within 0.021 mm (rms) in
  air. The glass that is missing in the table would change this.
- The table was read by an AI from the text of the patent and traced before it was taken.
