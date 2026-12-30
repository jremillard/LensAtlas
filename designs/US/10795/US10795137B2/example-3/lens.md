# Projection lens for a pocket projector, 7.84 mm, f/1.6

- lens: US10795137B2/example-3
- source: US10795137B2
- example: Third example, tables 7 to 9 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.84
- f_number: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

Small wide-angle projection lens, telecentric toward the display. By YOUNG OPTICS INC., from the
patent "Image-space telecentric lens". The glass and plastic lenses in front of the stop have
negative power together, the group behind it positive power with a cemented triplet next to the
stop. The image of the display is thrown 1.12 times as far as it is wide. The table goes from the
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
| 1 | 6.78 | 1.79 | 1.525 / 56.3 | element 1, asphere |
| 2 | 3.35 | 10.38 | air | asphere |
| 3 | -7.38 | 4.13 | 1.525 / 56.3 | element 2, asphere |
| 4 | -10.51 | 0.1 | air | asphere |
| 5 | 21.63 | 2.34 | 1.883 / 40.8 | element 3 |
| 6 | -79.29 | 7.07 | air |  |
| 7 | infinity | 5.01 | air | stop |
| 8 | 83.32 | 0.7 | 1.596 / 39.2 | element 4 |
| 9 | 9.29 | 6.1 | 1.618 / 63.3 | cemented, element 5 |
| 10 | -7.81 | 3.69 | 1.921 / 24 | cemented, element 6 |
| 11 | -14.83 | 0.5 | air |  |
| 12 | 110.89 | 4.07 | 1.525 / 56.3 | element 7, asphere |
| 13 | -16 | 9.186 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.6 | -1.21E-03 | 2.47E-05 | -2.97E-07 | 2.03E-09 | -5.8E-12 | -2.21E-16 |
| 2 | -1.88 | 1.1E-03 | -5.48E-05 | 2.38E-06 | -5.62E-08 | 6.74E-10 | -2.97E-12 |
| 3 | -0.372 | 1.4E-04 | -2.59E-07 | 3.3E-08 | -9.06E-10 | 2E-11 | 0 |
| 4 | -0.639 | 3.48E-05 | 5.62E-08 | -5.55E-09 | 1.68E-10 | -4.55E-13 | 0 |
| 12 | 0 | -2.94E-04 | -4.5E-06 | 1.26E-07 | -5.17E-09 | 9.42E-11 | -8.1E-13 |
| 13 | 0 | -1.76E-04 | -2.88E-06 | 6.39E-08 | -1.72E-09 | 2.21E-11 | -1.54E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| TT | length from surface 1 to surface 13 |  | 45.88 | mm | 0.02 | printed | Third example, tables 7 to 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last number of the table, 0.51, is only the space to the next part, which the patent does not
  list (a prism or a cover glass, it seems). The image plane is calculated for air.
- The largest image height is printed as H = 5.2. The lens reaches it at 33.7 degrees from the axis;
  this half field is calculated, not printed.
- Beams with 80 percent of the aperture at 0, 10, 20 and 33.7 degrees meet within 0.068 mm (rms) in
  air. The glass that is missing in the table would change this.
- The printed focal length, 7.84, does not follow; the table gives 7.721. The total length agrees,
  so the spaces are right and a radius or an index must be a little wrong. No single digit could be
  proven, so the table keeps the printed numbers. The value is left out below.
- The table was read by an AI from the text of the patent and traced before it was taken.
