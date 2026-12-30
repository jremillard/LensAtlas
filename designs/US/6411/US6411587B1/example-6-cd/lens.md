# Optical pickup with collimator and objective, 2 elements, set for a CD, 780 nm

- lens: US6411587B1/example-6-cd
- source: US6411587B1
- example: Table 11 in text.md
- type: optical pickup lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.7138
- wavelength_um: 0.78
- reading: AI

## Description

An optical pickup lens by Konica Corporation from the patent "Optical pickup optical system, optical
pickup apparatus, coupling optical system, coupling optical system lens and recording/reproduction
apparatus". It has 2 elements and 3 aspheric surfaces. The focal length is 3.7138 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints the optical path of the diffractive surface as B1 h² + B2 h⁴, in mm at 780 nm.
  The table below calls the terms C2 and C4.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 780 nm, first order. A negative C2 focuses.

## System

- Object at a distance of 21.97 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.066.
- Field: not given in the text.
- Image plane: the last surface, the far side of the cover plate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.3444 | 1.7 | 1.5255 | olefin resin, element 1 |
| 2 | -13.6486 | 5 | air | diffractive, asphere |
| 3 | 2.114 | 2.1995 | 1.5337 | olefin resin, element 2, asphere |
| 4 | -7.963 | 1.4 | air | asphere |
| 5 | infinity | 1.2 | 1.57 | cover plate of the disc |
| 6 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|---|
| 2 | -1.0016 | 0 | -1.4469E-05 | 0 | 0 | 0 | 0 |
| 3 | -1.1481 | 7.0764E-03 | -1.3388E-02 | 2.4084E-02 | -9.7636E-03 | 9.3136E-04 | -6.8008E-05 |
| 4 | -24.914 | 1.3775E-03 | -4.1269E-03 | 2.1236E-02 | -1.3895E-02 | 1.6631E-03 | -1.2138E-04 |

Diffractive terms, in mm of light path at 0.78 µm:

| surface | C2 | C4 |
|---|---|---|
| 2 | -0.00093281 | -8.2376E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image of the light source from surface 4, through the cover plate |  | 2.6 | mm | 0.005 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed focal lengths: collimator 23.00 mm (the table gives 23.00 mm), objective 3.39 mm (the
  table gives 3.387 mm).
- The front of the objective has three zones. This is the shape of the second zone (h from 1.279 to
  1.532 mm), which is made for the CD; its distance to surface 4 on the axis is printed as 2.1995
  mm. The first zone, which has the shape of the DVD setting, serves the CD too. FORMAT.md has no
  form for zones.
- The place of the diaphragm is not printed; the front of the objective is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
