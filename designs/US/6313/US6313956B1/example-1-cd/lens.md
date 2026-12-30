# Optical pickup with collimator and objective, 2 elements, set for a CD

- lens: US6313956B1/example-1-cd
- source: US6313956B1
- example: Tables 1 and 2 in text.md
- type: optical pickup lens
- elements: 2
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.7142
- wavelength_um: 0.78
- reading: AI

## Description

An optical pickup lens by Konica Corporation from the patent "Optical pickup apparatus and objective
lens". It has 2 elements and 3 aspheric surfaces. The focal length is 3.7142 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index for the light source of the CD; the patent does not print its exact wavelength here, 780 nm
  is taken.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 22 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.066.
- Field: not given in the text.
- Image plane: the last surface, the far side of the cover plate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.76 | 1.7 | 1.5337 | element 1 |
| 2 | -13.76 | 5 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 2.113 | 2.2 | 1.5337 | element 2, asphere |
| 5 | -7.927 | 1.39 | air | asphere |
| 6 | infinity | 1.2 | 1.55 | cover plate of the disc |
| 7 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.73763 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | -0.35133 | 1.5167E-05 | -1.3747E-03 | -1.1262E-04 | -1.3688E-05 | 1.9371E-04 | -2.1029E-04 | 9.8041E-06 |
| 5 | -39.49 | -1.9328E-03 | 9.9739E-03 | 4.308E-03 | -6.847E-03 | 1.8059E-04 | 1.3348E-03 | -1.2885E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image of the light source from surface 5, through the cover plate |  | 2.59 | mm | 0.006 | printed | Tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: K of surface 5 is printed as -0.39490 x 10^-2 and taken as -0.39490 x 10^+2.
  Then the light of the DVD is sharp within 0.004 mm up to a numerical aperture of 0.58; as printed
  it is spread over 0.2 mm. US6192021B1 of the same company has -0.24914 x 10^2 there.
- The front of the objective has three zones. This is the shape of the second zone (h from 1.32 to
  1.53 mm), which is made for the CD. The first zone has the shape of the DVD setting and serves the
  CD too. FORMAT.md has no form for zones.
- The table was read by an AI from the text of the patent and traced before it was taken.
