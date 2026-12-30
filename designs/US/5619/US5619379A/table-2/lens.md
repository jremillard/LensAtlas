# Aspheric eyepiece with a long eye distance, 4 elements, 10 mm

- lens: US5619379A/table-2
- source: US5619379A
- example: Embodiment 2, table 2
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for microscopes, telescopes or binoculars, by Nikon. A plastic negative lens with two
aspheric surfaces stands on the far side of the picture. It nearly removes the distortion over a
field of 50 degrees and keeps the eye 1.3 focal lengths away.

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
| 1 | infinity | 12.5 | air | eye |
| 2 | 112.11 | 4.2 | 1.6204 / 60.1 | element 1 |
| 3 | -14.37 | 0.2 | air |  |
| 4 | 14.05 | 7.2 | 1.6204 / 60.1 | element 2 |
| 5 | -11.88 | 2 | 1.7847 / 25.8 | element 3 |
| 6 | 247.5 | 8.77 | air |  |
| 7 | 37.45 | 2 | 1.4911 / 57.6 | element 4, asphere |
| 8 | 7.944 | -3.452336 | air | asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 7 | -1 | 0 | 1.185E-03 | -1.926E-05 | 4.956E-09 | -8.935E-09 |
| 8 | 0.758 | 0 | -7.539E-05 | -1.046E-05 | -1.426E-06 | 1.631E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | table 2 |
| f_G1 | focal length of the negative lens (surfaces 7 to 8) |  | -21 | mm | 0.05 | printed | table 2, f1 |
| f_G2 | focal length of the positive group (surfaces 2 to 6) |  | 12.23 | mm | 0.02 | printed | table 2, f2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the eye point, at the printed eye relief.
- The picture lies inside, between the positive group and the negative lens. The image distance is
  therefore negative.
- The patent writes the conic with 1 - k, so K = k - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
