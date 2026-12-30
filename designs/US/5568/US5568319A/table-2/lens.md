# Eyepiece with an aspheric correction plate, 4 elements, 18 mm

- lens: US5568319A/table-2
- source: US5568319A
- example: Embodiment 2, table 2
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18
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
| 1 | infinity | 14 | air | eye |
| 2 | -193.9 | 4 | 1.71300 / 53.9 | element 1 |
| 3 | -16.5 | 0.2 | air |  |
| 4 | 20 | 6 | 1.62230 / 53.1 | element 2 |
| 5 | -15 | 1 | 1.79504 / 28.6 | element 3 |
| 6 | 80 | 16.4 | air |  |
| 7 | infinity | 2.5 | 1.49108 / 57.6 | element 4, asphere |
| 8 | infinity | -5.422246 | air |  |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 7 | 0 | 1E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.072 | printed | table 2, f_e |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the eye point, at the printed distance d_7.
- The picture lies between the plate and the lenses, so the image distance is negative.
- In the text of table 2 the indexes and Abbe numbers have slipped to other rows. Put back in the
  order of the glasses (lens 2, lens 3, lens 4) they give the printed focal length within 0.001 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
