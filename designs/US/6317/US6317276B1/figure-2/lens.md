# Lens system of an optical disc player, collimator 22 mm and objective 3.3 mm

- lens: US6317276B1/figure-2
- source: US6317276B1
- example: Table in the text (29) to (34), FIG. 2, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.15
- numerical_aperture: 0.6
- wavelength_um: 0.65
- reading: AI

## Description

The whole light path of an optical disc player, from the laser to the bottom of the disc cover, by
Philips. The collimator is a plastic lens and a glass lens; together they cancel the change of focus
of the plastic objective when it gets warm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at about 650 nm, see the notes. The patent prints no Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints curvatures, here changed to radii (1 / curvature). Its aspheres are z = a2 r² +
  a4 r⁴ + ... without a sphere term. So the radius is 1 / (2 a2) and K is -1, which gives exactly
  that shape.
- The surfaces 51 to 58 of the patent are 1 to 8 here.

## System

- Object at a distance of 27.7849 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.09.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.7932378 | 2 | 1.489314 | asphere |
| 2 | -10.746879 | 1.1 | air | asphere |
| 3 | infinity | 1.6 | 1.776660 |  |
| 4 | 7.7580723 | 5 | air |  |
| 5 | 2.0146033 | 2.926 | 1.488510 | asphere |
| 6 | -4.2502398 | 1.35 | air | asphere |
| 7 | infinity | 0.6 | 1.580570 | disc cover |
| 8 | infinity | 0 | air | bottom of the disc cover |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 1.6476267E-04 | -3.6851582E-06 | -1.6673246E-06 | 0 | 0 | 0 | 0 |
| 2 | -1 | 5.4654947E-04 | -1.8450681E-05 | -1.1894212E-06 | 0 | 0 | 0 | 0 |
| 5 | -1 | 5.3402346E-03 | 9.6736058E-04 | -7.0966426E-04 | 5.3389531E-04 | -2.0281129E-04 | 3.6004705E-05 | -2.4642647E-06 |
| 6 | -1 | 1.6022656E-02 | 1.4144176E-02 | -1.6953307E-02 | 6.9994014E-03 | -1.0576552E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.15 |  | 0.0006 | printed | calculated: focal lengths 3.3 and 22.0 of the text |

## Printed but not compared

- The focal lengths of the collimator (22.0 mm) and the objective (3.3 mm) are for parts of the
  system. See the notes.

## Notes

- In the table the distance and the index of a row belong to the space in front of the surface. The
  object distance is 0.0010 + 27.7839. The sum is the printed length of 42.36086 mm.
- The headings "surface 50" and "surface 51" above the aspheric terms must be 51 and 52: a2 is half
  of the curvature of those.
- The groups alone have the focal lengths 22.03 mm (surfaces 1 to 4) and 3.304 mm (surfaces 5 and
  6); the text prints 22.0 and 3.3.
- Wavelength: not printed for the table. 0.65 is taken from the indices (SF11 has 1.7767 there).
- The table was read by an AI from the text of the patent and traced before it was taken.
- Aperture: the text names 0.6 as an example for such an objective. The value at the laser is this
  times the magnification.
