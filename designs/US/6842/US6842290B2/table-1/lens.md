# Objective of an array microscope, 7x, three plastic lenses

- lens: US6842290B2/table-1
- source: US6842290B2
- example: Table 1
- type: microscope objective
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.592
- reading: AI

## Description

A tiny microscope objective, 1.5 mm wide. Many of them stand side by side in an array and each one
shows a small part of the slide, so that a whole slide is scanned in one pass. All three lenses are
plastic. By DMetrix.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 592 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at a distance of 2.2939 from surface 1.
- Stop: surface 3.
- Aperture: 1.497 mm diameter at the stop.
- Field: object heights up to 0.8585.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.276 | 1 | ZEONEX E48R | patent surface 7, asphere |
| 2 | 0.621 | 2.844 | air | patent surface 6 |
| 3 | 1.66 | 1.7 | ZEONEX E48R | stop, patent surface 5, asphere |
| 4 | -1.871 | 0.05 | air | patent surface 4, asphere |
| 5 | 0.737 | 1 | ZEONEX E48R | patent surface 3, asphere |
| 6 | 1.422 | 0.2003 | air | patent surface 2 |
| 7 | infinity | 0.15 | 1.5167 | top of the cover glass, patent surface 1 |

The material behind the last surface is the cover glass, BK7, 1.5167 at 592 nm. ZEONEX E48R is a
plastic with the index 1.5303.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0.5 | 0 | 0 |
| 3 | 0 | -1.8E-02 | -1.7E-02 |
| 4 | -2.82 | 0 | 0 |
| 5 | -0.23 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance of the image behind the last surface, at the best place for rays near the axis | light from the sensor side | 0.15 | mm | 0.003 | printed | table 1, thickness of the cover glass |
| magnification | size of the image on the specimen divided by the size on the sensor | diameters 0.240 and 1.717 mm | 0.1398 |  | 0.001 | printed | table 1, diameters of object and image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Index of ZEONEX E48R: not printed. 1.5303 at 592 nm is close to the value of the maker (about
  1.53), and with it the image lies at the printed place, the magnification follows from the printed
  diameters, and the path difference on the axis is 0.04 waves at a numerical aperture of 0.65.
- Tables 2 to 5 show the same objective with small changes: a lens with a radius that is off by 0.5
  %, another cover glass, light of 525 nm. They are not entered as lenses of their own. In table 4
  surface 6 is printed as -1.621 instead of -0.621.
- Numerical aperture: not printed. The traced value for the printed stop is about 0.65.
- The table was read by an AI from the text of the patent and traced before it was taken.
