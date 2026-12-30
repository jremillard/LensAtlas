# Lens that images the field frame onto the mask of a wafer scanner, 3.74x, 193 nm

- lens: US6680803B2/table-3
- source: US6680803B2
- example: Table 3, in text.md
- type: lithography, lighting
- elements: 9
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: finite
- magnification: -3.74
- numerical_aperture: 0.18
- wavelength_um: 0.1933
- reading: AI

## Description

A lens by Carl Zeiss for the lighting system of a wafer scanner, called REMA objective. It images a
frame of movable blades onto the mask, 3.74 times larger. So the edge of the lit field is sharp, and
the angles of the light fit the projection lens behind it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 32.95 from surface 1.
- Stop: surface 9.
- Aperture: numerical aperture 0.18. It is the one on the side of the image.
- Field: object heights up to 15.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38.69 | 37.88 | 1.5014 | calcium fluoride |
| 2 | -73.41 | 0.9 | air |  |
| 3 | 2696.07 | 33.32 | 1.5014 | calcium fluoride |
| 4 | -191.13 | 0.9 | air |  |
| 5 | 329.78 | 41.98 | 1.5603 | quartz glass |
| 6 | -514.77 | 28.53 | air |  |
| 7 | 334.07 | 34.03 | 1.5603 | quartz glass, asphere |
| 8 | -570.33 | 161.49 | air |  |
| 9 | infinity | 6 | air | stop, aperture plane APE |
| 10 | 130.2 | 30.35 | 1.5603 | quartz glass, asphere |
| 11 | 324.12 | 99.95 | air |  |
| 12 | 211.39 | 11.4 | 1.5603 | quartz glass, asphere |
| 13 | 127.1 | 230.32 | air |  |
| 14 | infinity | 216.9 | air | plane without glass |
| 15 | -851.36 | 37.33 | 1.5603 | quartz glass |
| 16 | -237.99 | 0.9 | air |  |
| 17 | 133.05 | 46.59 | 1.5603 | quartz glass |
| 18 | 275.7 | 42.03 | air |  |
| 19 | 240.69 | 12 | 1.5603 | quartz glass, asphere |
| 20 | 101.8 | 91.62 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 2.4978 | -4.3481E-08 | -7.8594E-14 | -2.0935E-17 | 8.6082E-23 |
| 10 | -0.284 | -4.1616E-08 | -1.1523E-12 | -4.8136E-18 | -5.8384E-21 |
| 12 | -0.6222 | -3.5043E-08 | 1.0875E-12 | 2.1557E-16 | -3.6907E-21 |
| 19 | -0.9715 | -5.9896E-08 | -2.8284E-12 | 1.2407E-16 | 2.9936E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -3.74 |  | 0.015 | printed | Table 3, in text.md |
| image | paraxial image behind the last surface |  | 91.62 | mm | 0.8 | printed | Table 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first term of surface S320 is printed -5.9896E-04. That is a misprint for E-08: with E-04 no
  light gets through, with E-08 the light on the axis comes together within 8.7 wavelengths. The
  patent asks only for a blur below about 0.2 mm.
- The patent prints the eccentricity EX. The conic constant K is minus EX.
- The diameters in the table are left out; the aperture stop is 188.0 mm wide.
- The table was read by an AI from the text of the patent and traced before it was taken.
