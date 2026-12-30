# Projection lens for a pocket projector, 7.91 mm, f/2.1

- lens: US10795137B2/example-2
- source: US10795137B2
- example: Second example, tables 4 to 6 in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.91
- f_number: 2.1
- wavelength_um: 0.5876
- reading: AI

## Description

Small wide-angle projection lens, telecentric toward the display. By YOUNG OPTICS INC., from the
patent "Image-space telecentric lens". The glass and plastic lenses in front of the stop have
negative power together, the group behind it positive power with a cemented triplet next to the
stop. The image of the display is thrown 1.2 times as far as it is wide. The table goes from the
screen to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.95.
- Image plane: calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.06 | 1.5 | 1.525 / 56.3 | element 1, asphere |
| 2 | 3.78 | 6.15 | air | asphere |
| 3 | 11.52 | 3.23 | 1.806 / 40.9 | element 2 |
| 4 | -33.37 | 2.73 | air |  |
| 5 | infinity | 2.86 | air | stop |
| 6 | -10.37 | 0.8 | 1.548 / 45.8 | element 3 |
| 7 | 11.44 | 4.39 | 1.618 / 63.3 | cemented, element 4 |
| 8 | -5.12 | 0.8 | 1.847 / 23.8 | cemented, element 5 |
| 9 | -9.49 | 3.44 | air |  |
| 10 | 10.86 | 3.05 | 1.525 / 56.3 | element 6, asphere |
| 11 | -35.73 | 8.323 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -45.7 | -2.25E-04 | 6.28E-06 | -9.02E-08 | 4.14E-10 | 1.59E-12 |
| 2 | -0.804 | -1.21E-03 | 3.63E-05 | -7.75E-07 | 3.47E-09 | 5.68E-11 |
| 10 | 0 | -3.46E-05 | -4.64E-06 | 8.82E-08 | 7.61E-11 | -4.24E-11 |
| 11 | 0 | 2.86E-04 | -6.3E-06 | 1.17E-07 | -7.37E-10 | -3.18E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 7.91 | mm | 0.03 | printed | Second example, tables 4 to 6 in text.md |
| TT | length from surface 1 to surface 11 |  | 28.95 | mm | 0.02 | printed | Second example, tables 4 to 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last number of the table, 0.81, is only the space to the next part, which the patent does not
  list (a prism or a cover glass, it seems). The image plane is calculated for air.
- The largest image height is printed as H = 4.95. The lens reaches it at 31.9 degrees from the
  axis; this half field is calculated, not printed.
- Beams with 80 percent of the aperture at 0, 10, 20 and 31.9 degrees meet within 0.008 mm (rms) in
  air. The glass that is missing in the table would change this.
- The table was read by an AI from the text of the patent and traced before it was taken.
