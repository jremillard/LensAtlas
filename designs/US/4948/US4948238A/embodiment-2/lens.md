# Projection lens for an excimer laser stepper with few lenses

- lens: US4948238A/embodiment-2
- source: US4948238A
- example: Second embodiment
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

- Object at a distance of 226.662 from surface 1.
- Stop: not given in the text. The image side is telecentric.
- Numerical aperture at the object 0.09.
- Field: image heights up to 10.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 361.1966 | 17.861 | silica | asphere |
| 2 | 149.2153 | 429.297 | air |  |
| 3 | -2254.465 | 16.824 | silica | asphere |
| 4 | 489.8852 | 247.598 | air |  |
| 5 | 2993.532 | 52.384 | silica | asphere |
| 6 | -564.717 | 21.052 | air |  |
| 7 | 1029.028 | 64.766 | silica |  |
| 8 | -632.4123 | 283.667 | air |  |
| 9 | 280.79 | 48.378 | silica |  |
| 10 | 920.3827 | 46.114 | air |  |
| 11 | 174.9364 | 45.734 | silica |  |
| 12 | 348.2636 | 124.315 | air | asphere |
| 13 | -254.22 | 16.855 | silica | asphere |
| 14 | -2140.726 | 12.10181 | air |  |

silica: index 1.560769 at 193 nm. The patent does not name the material.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.946 | 4.194E-08 | 2.179E-13 | -1.844E-16 | 3.136E-20 |
| 3 | -369.862 | -1.603E-08 | 2.167E-13 | -4.502E-18 | 2.483E-22 |
| 5 | 29.473 | -1.31E-09 | -7.525E-15 | 2.489E-20 | -2.782E-25 |
| 12 | 0.0327 | -1.065E-09 | -1.233E-13 | 8.755E-19 | 1.161E-23 |
| 13 | -62.855 | -7.389E-07 | 2.93E-10 | -2.209E-14 | -6.476E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | text behind the table |
| f3 | focal length of the third lens, surfaces 5 and 6 | in air | 851.722 | mm | 6.8 | printed | text behind the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says nothing about it. With a stop at surface 1 most light of the picture edge does not
  get through. If the middle rays leave parallel to the axis (telecentric), the whole picture up to
  10.6 mm is sharp within 0.6 µm (root mean square), so this is used here.
- Aperture: calculated from the printed numerical aperture of 0.45 at the image and the
  magnification.
- Object distance and image distance: the patent prints neither. The object distance used here gives
  the printed magnification of 1/5, and the last thickness is the paraxial image.
- The table was read by an AI from the text of the patent and traced before it was taken.
