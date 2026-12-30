# Eyepiece with an aspheric correction plate, 4 elements, 12 mm

- lens: US5568319A/table-5
- source: US5568319A
- example: Embodiment 5, table 5
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Nikon with ordinary lenses and a thin plastic plate near the picture. One side of the
plate is aspheric and has almost no focusing power. It takes away the distortion, the hardest fault
to correct in a wide-field eyepiece.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent lists the lens from the picture to the eye. It is turned round here, so that the light
  starts at the eye: the order is reversed and all radii have the other sign.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 11.9 | air | eye |
| 2 | -50.98 | 4 | 1.62041 / 60.1 | element 1 |
| 3 | -10.8 | 0.2 | air |  |
| 4 | 13 | 6 | 1.58913 / 61.1 | element 2 |
| 5 | -13 | 2 | 1.80518 / 25.3 | element 3 |
| 6 | 140 | 1.5 | air |  |
| 7 | 50 | 1.5 | 1.49108 / 57.6 | element 4, asphere |
| 8 | infinity | 4.505643 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 7 | 0 | -2.15E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.048 | printed | table 5, f_e |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the eye point, at the printed distance d_7.
- The printed f_e fits the whole lens with the plate, 12.000 mm. Without the plate, which is not
  flat here, it would be 12.69 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
