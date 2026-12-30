# Optical pickup with two lenses, set for a DVD, 635 nm

- lens: US6192021B1/table-14-dvd
- source: US6192021B1
- example: Tables 14 and 15 in text.md
- type: optical pickup lens
- elements: 2
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.43
- wavelength_um: 0.635
- reading: AI

## Description

An optical pickup lens by Konica Corporation from the patent "Optical pickup apparatus". It has 2
elements and 3 aspheric surfaces. The focal length is 3.43 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 635 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.154 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.099.
- Field: not given in the text.
- Image plane: the last surface, the far side of the cover plate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.284 | 1.4 | 1.5383 | element 1 |
| 2 | -9.257 | 6 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 1.638 | 1.7 | 1.5383 | element 2, asphere |
| 5 | -6.793 | 1.3 | air | asphere |
| 6 | infinity | 0.6 | 1.58 | cover plate of the disc |
| 7 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|---|
| 2 | -0.70672 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | -1.081 | 6.7031E-03 | -4.2797E-03 | 2.3602E-02 | -7.6855E-03 | 4.8711E-05 | 4.6208E-04 |
| 5 | -11.225 | 8.0457E-03 | -7.8604E-03 | 5.3359E-02 | -4.1948E-02 | 1.3052E-02 | -2.4357E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.43 | mm | 0.0137 | printed | Tables 14 and 15 in text.md |
| mag | magnification |  | -0.16502 |  | 0.001 | printed | Tables 14 and 15 in text.md |
| image | image of the light source from surface 5, through the cover plate |  | 1.9 | mm | 0.004 | printed | Tables 14 and 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed focal lengths: first lens 16.0 mm, objective 2.64 mm; the table gives 16.00 and 2.638 mm
  at 635 nm.
- The front of the objective has three zones. This is the shape of the first (h below 1.47 mm) and
  the third zone (h above 1.53 mm). FORMAT.md has no form for zones.
- The table was read by an AI from the text of the patent and traced before it was taken.
