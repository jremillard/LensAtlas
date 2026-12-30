# Optical pickup with diffractive collimator and objective, 2 elements, 400 nm, magnification -1/7

- lens: US6411587B1/example-5
- source: US6411587B1
- example: Table 10 in text.md
- type: optical pickup lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.8405
- wavelength_um: 0.4
- reading: AI

## Description

An optical pickup lens by Konica Corporation from the patent "Optical pickup optical system, optical
pickup apparatus, coupling optical system, coupling optical system lens and recording/reproduction
apparatus". It has 2 elements and 4 aspheric surfaces. The focal length is 2.8405 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 400 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints the optical path of the diffractive surface as B2 h² + B4 h⁴ + …, in mm. The
  table below calls the terms C2, C4 and so on.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 400 nm, first order. A negative C2 focuses.

## System

- Object at a distance of 11.0985 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.1143.
- Field: not given in the text.
- Image plane: the last surface, the far side of the cover plate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.41371 | 2 | 1.5244 | olefin resin, element 1, asphere |
| 2 | -38.42175 | 5 | air | diffractive, asphere |
| 3 | 1.72078 | 3.15 | 1.8561 | M-NbFD82, element 2, asphere |
| 4 | -1.92753 | 0.213 | air | asphere |
| 5 | infinity | 0.1 | 1.62 | cover plate of the disc |
| 6 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 730.266224 | 1.06001E-03 | 1.28739E-04 | 1.02206E-05 | 1.81273E-06 | 0 | 0 | 0 |
| 2 | -13.398 | 9.8955E-04 | 8.3858E-05 | 1.4294E-05 | 2.3252E-06 | 0 | 0 | 0 |
| 3 | -0.319957 | -8.97201E-04 | -1.32966E-03 | 5.67005E-04 | -4.88314E-04 | 3.37127E-05 | 4.2669E-05 | -2.00712E-05 |
| 4 | -126.718 | 4.46627E-01 | -3.7437E+00 | 1.2863E+01 | -1.76551E+01 | -2.52229E-04 | 0 | 0 |

Diffractive terms, in mm of light path at 0.4 µm:

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | -0.030962 | -7.3877E-05 | 8.3657E-06 | -7.6236E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mag | magnification |  | -0.14286 |  | 0.001 | printed | Table 10 in text.md |
| image | image of the light source from surface 4, through the cover plate |  | 0.313 | mm | 0.003 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed focal lengths: objective 1.76 mm (the table gives 1.765 mm), collimator 12.32 mm (the
  table gives 12.32 mm).
- The indices are those of table 1 of the patent for 400 nm: olefin resin 1.5244, M-NbFD82 1.8561.
  The index of the polycarbonate cover plate is not printed; 1.62 is taken. The light is then sharp
  within 0.0013 mm at a numerical aperture of 0.8.
- The place of the diaphragm is not printed; the front of the objective is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
