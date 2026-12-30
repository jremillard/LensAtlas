# Optical pickup with collimator and objective, 2 elements, set for a CD

- lens: US6313956B1/example-2-cd
- source: US6313956B1
- example: Tables 3 and 4 in text.md
- type: optical pickup lens
- elements: 2
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.7157
- wavelength_um: 0.78
- reading: AI

## Description

An optical pickup lens by Konica Corporation from the patent "Optical pickup apparatus and objective
lens". It has 2 elements and 3 aspheric surfaces. The focal length is 3.7157 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index for the light source of the CD; the patent does not print its exact wavelength here, 780 nm
  is taken.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 13.3 from surface 1.
- Stop: surface 5.
- Numerical aperture at the object 0.066.
- Field: not given in the text.
- Image plane: the last surface, the far side of the cover plate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.5107 | beam splitter, drawn as a plate |
| 2 | infinity | 2 | air |  |
| 3 | 116.76 | 1.7 | 1.5337 | element 1 |
| 4 | -13.76 | 5 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 2.121 | 2.2 | 1.5337 | element 2, asphere |
| 7 | -7.778 | 1.48 | air | asphere |
| 8 | infinity | 1.2 | 1.55 | cover plate of the disc |
| 9 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.73763 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | -0.28054 | -3.2246E-03 | 2.3511E-03 | -1.6701E-03 | -7.498E-04 | 2.4736E-04 | 1.707E-05 | -2.3472E-05 |
| 7 | -17.337 | 2.981E-05 | 1.1209E-02 | 5.4336E-03 | -6.7903E-03 | -3.9713E-05 | 1.1923E-03 | -9.6232E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image of the light source from surface 7, through the cover plate |  | 2.68 | mm | 0.006 | printed | Tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: K of surface 7 is printed as -0.17337 x 10^-2 and taken as -0.17337 x 10^+2.
  Then the light of the DVD is sharp within 0.004 mm up to a numerical aperture of 0.58; as printed
  it is spread over 0.2 mm. US6192021B1 of the same company has -0.24914 x 10^2 there.
- The front of the objective has three zones. This is the shape of the second zone (h from 1.31 to
  1.52 mm), which is made for the CD. The first zone has the shape of the DVD setting and serves the
  CD too. FORMAT.md has no form for zones.
- Printed focal length of the objective: 3.38 mm; the table gives 3.384 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
