# Projection lens for an excimer laser stepper with few lenses

- lens: US4948238A/embodiment-3
- source: US4948238A
- example: Third embodiment
- type: lithography, lenses
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100.0
- magnification: -0.2
- numerical_aperture: 0.45
- wavelength_um: 0.193
- reading: AI

## Description

A reducing lens for 193 nm made of fused silica. Two negative lenses in front flatten the field; one
weak aspheric lens and the strong rear group work like a Schmidt camera, whose corrector removes
coma and spherical aberration. So seven lenses are enough.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 193 nm, as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 236.744 from surface 1.
- Stop: not given in the text. The image side is telecentric.
- Numerical aperture at the object 0.09.
- Field: image heights up to 10.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 505.35 | 3 | silica | asphere |
| 2 | 165 | 521.55 | air |  |
| 3 | -2176.43 | 3 | silica | asphere |
| 4 | 479.6 | 247.377 | air |  |
| 5 | 2477.59 | 50 | silica | asphere |
| 6 | -526.19 | 11.522 | air |  |
| 7 | 1345.96 | 50 | silica |  |
| 8 | -613.45 | 356.208 | air |  |
| 9 | 294.27 | 30 | silica |  |
| 10 | 1232.07 | 30.02 | air |  |
| 11 | 193.41 | 22 | silica |  |
| 12 | 352.15 | 161.144 | air | asphere |
| 13 | -160.738 | 3 | silica | asphere |
| 14 | -301.644 | 17.26072 | air |  |

silica: index 1.560769 at 193 nm. The patent does not name the material.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.302 | 2.593E-08 | 3.952E-13 | -2.14E-16 | 3.756E-20 |
| 3 | -184.4 | -1.541E-08 | 7.278E-14 | -2.926E-19 | 6.444E-23 |
| 5 | 41.24 | -1.168E-09 | -6.467E-15 | 2.09E-20 | -1.21E-25 |
| 12 | 0.029 | -1.084E-09 | -3.27E-14 | -3.17E-19 | 2.105E-24 |
| 13 | -16.008 | -5.892E-07 | 2.437E-10 | -2.21E-14 | -6.476E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text behind the table |
| f3 | focal length of the third lens, surfaces 5 and 6 | in air | 778.62 | mm | 6.2 | printed | text behind the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says nothing about it. With a stop at surface 1 most light of the picture edge does not
  get through. If the middle rays leave parallel to the axis (telecentric), the whole picture up to
  10.6 mm is sharp within 0.3 µm (root mean square), so this is used here.
- Aperture: calculated from the printed numerical aperture of 0.45 at the image and the
  magnification.
- Object distance and image distance: the patent prints neither. The object distance used here gives
  the printed magnification of 1/5, and the last thickness is the paraxial image.
- The table was read by an AI from the text of the patent and traced before it was taken.
