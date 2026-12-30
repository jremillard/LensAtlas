# Lens group that lights the mask of a wafer scanner, 193 nm, 488 mm

- lens: US6680803B2/table-1
- source: US6680803B2
- example: Table 1, in text.md
- type: lithography, lighting
- elements: 5
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- numerical_aperture: 0.18
- wavelength_um: 0.1933
- reading: AI

## Description

A lens group by Carl Zeiss for the lighting system of a wafer scanner. It takes light from the
aperture plane and lights a field 116 mm wide. Its aberrations are set on purpose, so that the light
meets the mask at the same angles that the projection lens expects.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 187.9.
- Half field: 6.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 15.59 | air | stop, aperture plane APE |
| 2 | 260.32 | 39.87 | 1.5603 | quartz glass, asphere |
| 3 | 567.25 | 135.51 | air |  |
| 4 | 234.09 | 15 | 1.5603 | quartz glass, asphere |
| 5 | 180.39 | 259.04 | air |  |
| 6 | infinity | 206.08 | air | plane without glass |
| 7 | 1539.49 | 38.23 | 1.5603 | quartz glass |
| 8 | -306.69 | 52.29 | air |  |
| 9 | 130.37 | 52.39 | 1.5603 | quartz glass |
| 10 | 844.68 | 15.14 | air |  |
| 11 | infinity | 5.86 | 1.5603 | quartz glass, asphere |
| 12 | 100.69 | 79.74 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.613 | -9.1133E-09 | 1.0931E-12 | -1.1885E-16 | 4.3105E-21 |
| 4 | -3.5118 | 2.6731E-08 | -1.1221E-12 | 7.9601E-17 | -4.1294E-21 |
| 11 | 0 | -5.5586E-08 | 4.358E-12 | -1.9413E-16 | 2.391E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image behind the last surface |  | 79.74 | mm | 3 | printed | Table 1, in text.md |
| image_height | height of the ray through the middle of the stop | 6.3 degrees | 58 | mm | 0.3 | printed | text to Table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A ray through the middle of the stop at 6.3 degrees meets the image at 58.0 mm, as printed.
- Surface S111 is printed with the radius 555.42 and the eccentricity 2.0197E+12. A surface like
  that is flat everywhere except in the very middle point, so it is given here as a plane with the
  four printed aspheric terms. The printed focal length of 487.7 mm counts the radius 555.42 in the
  middle point. The plane gives 525 mm; that is what the light sees.
- The patent prints the eccentricity EX. The conic constant K is minus EX: with this sign the light
  comes together.
- The patent allows a blur of 0.16 mm; this lens needs even lighting, not a sharp picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
