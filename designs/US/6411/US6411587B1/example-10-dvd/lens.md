# Optical pickup with collimator and objective, 2 elements, set for a DVD, 650 nm

- lens: US6411587B1/example-10-dvd
- source: US6411587B1
- example: Table 16 in text.md
- type: optical pickup lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.4653
- wavelength_um: 0.65
- reading: AI

## Description

An optical pickup lens by Konica Corporation from the patent "Optical pickup optical system, optical
pickup apparatus, coupling optical system, coupling optical system lens and recording/reproduction
apparatus". It has 2 elements and 4 aspheric surfaces. The focal length is 4.4653 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 650 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 25.24 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.088.
- Field: not given in the text.
- Image plane: the last surface, the far side of the cover plate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.00449 | 2.8 | 1.5295 | olefin resin, element 1, asphere |
| 2 | 9.93359 | 5 | air | asphere |
| 3 | 2.114 | 2.2 | 1.5377 | olefin resin, element 2, asphere |
| 4 | -7.963 | 1.76 | air | asphere |
| 5 | infinity | 0.6 | 1.58 | cover plate of the disc |
| 6 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|---|
| 1 | 1.26242 | 0 | 1.14868E-04 | 0 | 9.41863E-05 | -5.20155E-06 | -2.82765E-08 |
| 2 | 6.10689 | 0 | 1.16813E-03 | 0 | 2.77707E-04 | -1.17626E-05 | 1.27423E-06 |
| 3 | -0.977 | 6.3761E-04 | 3.6688E-04 | 8.3511E-03 | -3.7296E-03 | 4.6548E-04 | -4.3124E-05 |
| 4 | -24.914 | 1.3775E-03 | -4.1269E-03 | 2.1236E-02 | -1.3895E-02 | 1.6631E-03 | -1.2138E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image of the light source from surface 4, through the cover plate |  | 2.36 | mm | 0.005 | printed | Table 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Printed focal lengths: collimator 23.00 mm (the table gives 23.00 mm), objective 3.36 mm (the
  table gives 3.364 mm).
- The front of the objective has three zones. This is the shape of the first (h below 1.279 mm) and
  the third zone (h above 1.532 mm), which serve the DVD. FORMAT.md has no form for zones.
- The place of the diaphragm is not printed; the front of the objective is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
