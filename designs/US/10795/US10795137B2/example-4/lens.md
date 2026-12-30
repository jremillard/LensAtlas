# Projection lens for a pocket projector, 7.69 mm, f/1.7

- lens: US10795137B2/example-4
- source: US10795137B2
- example: Fourth example, tables 10 to 12 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.69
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
| 1 | 5.91 | 1.86 | 1.525 / 56.3 | element 1, asphere |
| 2 | 3.25 | 8.22 | air | asphere |
| 3 | -8.59 | 5.87 | 1.525 / 56.3 | element 2, asphere |
| 4 | -15.19 | 0.1 | air | asphere |
| 5 | 12.11 | 3.4 | 1.835 / 42.7 | element 3 |
| 6 | 159.07 | 5.6 | air |  |
| 7 | infinity | 1.79 | air | stop |
| 8 | -11.77 | 1.2 | 1.532 / 48.8 | element 4 |
| 9 | 9.78 | 6.04 | 1.497 / 81.5 | cemented, element 5 |
| 10 | -5.37 | 1.2 | 1.904 / 31.3 | cemented, element 6 |
| 11 | -8.05 | 0.1 | air |  |
| 12 | -29.14 | 2.39 | 1.525 / 56.3 | element 7, asphere |
| 13 | -19.89 | 0.1 | air | asphere |
| 14 | 29.15 | 5.5 | 1.497 / 81.5 | element 8 |
| 15 | -13.61 | 9.791 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.708 | -1.07E-03 | 7.34E-06 | -2.82E-08 | -1.92E-10 | 6.84E-13 |
| 2 | -1.57 | 1.14E-03 | -3.13E-05 | 6.36E-07 | -2.93E-09 | -4.39E-11 |
| 3 | 0 | 4.21E-04 | -9.98E-07 | 5.84E-08 | -2.55E-10 | -8.65E-13 |
| 4 | 0 | 1.68E-04 | -4.97E-07 | 2.21E-08 | -2.89E-10 | 2.62E-12 |
| 12 | 0 | -5.56E-04 | -8.12E-07 | -5.38E-08 | 3.13E-09 | -1.36E-12 |
| 13 | 0 | -2.95E-04 | 7.67E-08 | 9.76E-09 | 7.48E-10 | 2.1E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 7.69 | mm | 0.03 | printed | Fourth example, tables 10 to 12 in text.md |
| TT | length from surface 1 to surface 15 |  | 43.36 | mm | 0.02 | printed | Fourth example, tables 10 to 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last number of the table, 0.95, is only the space to the next part, which the patent does not
  list (a prism or a cover glass, it seems). The image plane is calculated for air.
- The largest image height is printed as H = 5.2. The lens reaches it at 33.9 degrees from the axis;
  this half field is calculated, not printed.
- Beams with 80 percent of the aperture at 0, 10, 20 and 33.9 degrees meet within 0.020 mm (rms) in
  air. The glass that is missing in the table would change this.
- The table was read by an AI from the text of the patent and traced before it was taken.
