# Endoscope objective for the relay lens chains, 67 degrees

- lens: US6163401A/objective
- source: US6163401A
- example: Objective lens system of FIG. 10, in text.md
- type: endoscope
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 33.6
- wavelength_um: 0.5876
- reading: AI

## Description

The front lens of a rigid endoscope by Olympus. A prism of glass turns the view. The rays leave it
parallel to the axis for every point of the picture, as the relay lenses behind it need.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.0104.
- Field: object heights up to 19.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.76900 / 64.15 |  |
| 2 | infinity | 0.2 | air |  |
| 3 | 16.5652 | 1.3 | 1.78472 / 25.71 | asphere |
| 4 | infinity | 0.4 | 1.58144 / 40.75 |  |
| 5 | 1.2 | 0.8 | air |  |
| 6 | infinity | 2.5637 | 1.80610 / 40.95 |  |
| 7 | infinity | 6.7963 | 1.80610 / 40.95 | stop |
| 8 | -4.321 | 0.3 | air |  |
| 9 | 8.292 | 3 | 1.60311 / 60.70 |  |
| 10 | -3.156 | 1 | 1.84666 / 23.89 |  |
| 11 | -13.844 | 2.83 | air |  |
| 12 | -2.72 | 1 | 1.58144 / 40.75 |  |
| 13 | infinity | 2.3 | 1.60311 / 60.70 |  |
| 14 | -3.983 | 2.97 | air |  |
| 15 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 5.8044E-03 | -3.7284E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | object at 30 mm | 0 | mm | 0.003 | printed | the last plane of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: 30 mm, printed as D0. The image lies on the last plane of the table.
- Printed: F-number 4.967, full field angle 67.28 degrees, image height 2.18 mm, exit pupil at
  infinity.
- Stop: not marked. The plane between the two glass blocks makes the rays leave parallel to the
  axis, as printed.
- Field: calculated from the printed angle. Aperture: the printed F-number times the magnification
  of 0.104.
- The prism is drawn unfolded in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
