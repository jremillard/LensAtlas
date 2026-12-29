# Infrared telescope with mirrors, 20 times, for 4 and 10 micrometers

- lens: US4714307A/example-1
- source: US4714307A
- example: Example I, first table in text.md
- type: telescope, mirrors and lenses
- elements: 9
- surfaces: sphere, mirror
- materials: germanium, zinc selenide, zinc sulphide; two indices each
- configurations: 1
- object: infinity
- half_field_deg: 1.8
- wavelength_um: 10, 4
- reading: AI

## Description

A telescope for heat cameras, by Pilkington. It makes angles 20 times larger and works at 3 to 5 and
at 8 to 12 micrometers. A spherical main mirror of about 200 mm sends the light to a secondary
mirror made of three lenses with a silvered back, which corrects the color. Four germanium lenses
make the light parallel again. All surfaces are spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive indices are given at 10 and at 4 micrometers.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 200.
- Half field: 1.8 degrees.
- Image plane: none, the light leaves parallel. The last thickness is the distance to the printed
  exit pupil.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -586.064 | -196.07 | mirror | primary mirror, patent surface R1 |
| 2 | sphere | -783.781 | -3.81 | ZnSe | patent surface R2 |
| 3 | sphere | -165.261 | -0.762 | air | patent surface R3 |
| 4 | sphere | -143.865 | -7.62 | ZnS | patent surface R4 |
| 5 | sphere | -210.234 | -7.62 | air | patent surface R5 |
| 6 | sphere | -836.379 | -13.97 | Ge | patent surface R6 |
| 7 | sphere | -1055.431 | 13.97 | mirror | secondary mirror, back of the lens, patent surface R7 |
| 8 | sphere | -836.379 | 7.62 | air | patent surface R6 |
| 9 | sphere | -210.234 | 7.62 | ZnS | patent surface R5 |
| 10 | sphere | -143.865 | 0.762 | air | patent surface R4 |
| 11 | sphere | -165.261 | 3.81 | ZnSe | patent surface R3 |
| 12 | sphere | -783.781 | 190.525 | air | patent surface R2 |
| 13 | sphere | 87.336 | 6.35 | Ge | patent surface R8 |
| 14 | sphere | 159.102 | 38.786 | air | patent surface R9 |
| 15 | sphere | -75.415 | 2.54 | Ge | patent surface R10 |
| 16 | sphere | 458.89 | 2.449 | air | patent surface R11 |
| 17 | sphere | -107.687 | 15.89 | Ge | patent surface R12 |
| 18 | sphere | -56.244 | 0.5 | air | patent surface R13 |
| 19 | sphere | 56.523 | 4.395 | Ge | patent surface R14 |
| 20 | sphere | 117.914 | 17.88 | air | patent surface R15 |
| 21 | sphere | infinity |  |  | image |

Indices of the patent at 10 and 4 micrometers: germanium (Ge) 4.00324 and 4.0240, zinc selenide
(ZnSe) 2.40655 and 2.4332, zinc sulphide (ZnS) 2.2002 and 2.2550. A mirror sends the light back into
the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification |  | 20 |  | 0.1 | printed | text after the table |
| exit_pupil | diameter of the exit pupil |  | 10 | mm | 0.05 | printed | text after the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Traced: the angular magnification is 20.04 at 10 micrometers and 20.01 at 4, and rays of the full
  aperture leave parallel to the axis within 1 milliradian.
- The exit pupil is printed 17.88 mm behind the last surface. With the stop at the main mirror it is
  calculated 20.5 mm behind it, so the stop is probably somewhere else.
- The secondary mirror is passed twice, so its surfaces are listed twice. Thicknesses inside it are
  printed once.
- Example II of the patent is not in LensAtlas: with its printed numbers the light does not leave
  parallel and the magnification is 21.7, so at least one number is a misprint. More than one
  correction would fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
