# Projection lens for a pocket projector, 7.92 mm, f/2

- lens: US10795137B2/example-1
- source: US10795137B2
- example: First example, tables 1 to 3 in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.92
- f_number: 2.0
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
| 1 | 23.43 | 1.41 | 1.525 / 56.3 | element 1, asphere |
| 2 | 4.01 | 4.14 | air | asphere |
| 3 | 8.61 | 3.69 | 1.834 / 37.2 | element 2 |
| 4 | -98.59 | 2.53 | air |  |
| 5 | infinity | 2.02 | air | stop |
| 6 | -7.12 | 0.65 | 1.517 / 52.4 | element 3 |
| 7 | 12.75 | 3.88 | 1.618 / 63.3 | cemented, element 4 |
| 8 | -4.41 | 3.15 | 1.923 / 18.9 | cemented, element 5 |
| 9 | -8.85 | 0.72 | air |  |
| 10 | 11.47 | 5.1 | 1.525 / 56.3 | element 6, asphere |
| 11 | -20.18 | 8.703 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -81.8 | -1.62E-04 | 4.18E-06 | -7.41E-08 | 5.9E-10 |
| 2 | -0.942 | -7.42E-04 | 3.84E-05 | -1.14E-06 | 1.69E-08 |
| 10 | 0 | -2.65E-05 | -5.45E-07 | 4.37E-08 | 8.35E-11 |
| 11 | 0 | 3.14E-04 | -6.99E-07 | 6.34E-09 | 1.27E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 7.92 | mm | 0.03 | printed | First example, tables 1 to 3 in text.md |
| TT | length from surface 1 to surface 11 |  | 27.29 | mm | 0.02 | printed | First example, tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last number of the table, 1.18, is only the space to the next part, which the patent does not
  list (a prism or a cover glass, it seems). The image plane is calculated for air.
- The largest image height is printed as H = 4.95. The lens reaches it at 31.9 degrees from the
  axis; this half field is calculated, not printed.
- Beams with 80 percent of the aperture at 0, 10, 20 and 31.9 degrees meet within 0.013 mm (rms) in
  air. The glass that is missing in the table would change this.
- The table was read by an AI from the text of the patent and traced before it was taken.
