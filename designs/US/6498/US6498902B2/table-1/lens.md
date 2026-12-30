# Display inside a viewfinder: prism with a correcting surface, relay lens and eyepiece, 19 mm

- lens: US6498902B2/table-1
- source: US6498902B2
- example: Table 1 in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The optics that bring a small display into the viewfinder of a camera, by Pentax. Light from the
display enters a prism whose back carries a weak aspheric surface, then passes the condenser lens,
the relay lens and the eyepiece of the finder. The eye sees the display sharp together with the
scene.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.938 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.49176 / 57.4 | element 1 |
| 2 | infinity | 4 | air | asphere |
| 3 | 50.752 | 5 | 1.6968 / 55.5 | element 2 |
| 4 | -21.4 | 25.5 | air |  |
| 5 | -7.7 | 5.8 | 1.84666 / 23.8 | element 3 |
| 6 | 19.865 | 6.3 | 1.70154 / 41.2 | element 4 |
| 7 | -13.25 | 0.6 | air |  |
| 8 | 57.346 | 3.6 | 1.7725 / 49.6 | element 5 |
| 9 | -30.734 | 42.7 | air |  |
| 10 | 7.7 | 4.2 | 1.84666 / 23.8 | element 6 |
| 11 | 6.564 | 15.35 | air |  |
| 12 | 20.902 | 6 | 1.49176 / 57.4 | element 7 |
| 13 | -9.896 | 15 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -1.2E-04 | 0 |
| 13 | -1 | 6.641E-05 | 2.858E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length of surfaces 3 to 13 |  | 18.99 | mm | 0.02 | printed | text.md, paragraph 47 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length of surfaces 3 to 13 comes out as -18.990 mm; the minus sign says that there is a
  picture inside. The patent prints 18.99.
- The aspheric surface 2 is used off its axis in the camera: the display light goes through it 4.44
  mm above the axis. The table and this file are for the plain system on one axis.
- The table prints no distance from the display to surface 1. The text prints 4.62 mm for the
  reduced distance from the display to surface 2; minus 4.0 / 1.49176 mm of glass, 1.938 mm of air
  are left. The light then reaches the eye with -1.1 diopters.
- Surfaces 3 to 13 are the finder itself. Its intermediate image lies about 8.6 mm in front of
  surface 3.
- The table was read by an AI from the text of the patent and traced before it was taken.
