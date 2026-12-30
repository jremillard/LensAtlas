# Single aspheric lens for optical discs, NA 0.35, center thickness 0.57151 f, embodiment 1

- lens: US5015078A/embodiment-1
- source: US5015078A
- example: Embodiment 1, in text.md
- type: optical disc lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- half_field_deg: 1.2
- wavelength_um: 0.83
- reading: AI

## Description

A tiny single lens by Canon for reading and writing optical discs with an infrared laser. It takes a
parallel beam and focuses it through the thin cover plate of the disc. Both faces are aspheres with
even and odd powers.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 830 nm. The patent prints no Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Aspheric terms with odd powers (A3, A5 and so on) use the distance from the axis, which is never
  negative.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 0.7.
- Half field: 1.2 degrees.
- Image plane: the back of the plate, where the disc stores its data.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.657226 | 0.57151 | 1.57532 | asphere |
| 2 | -3.15037 | 0.65404 | air | asphere |
| 3 | infinity | 0.04285 | 1.50974 | cover plate of the disc |
| 4 | infinity | 0 | air |  |

Materials are index at 830 nm.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.11755E-03 | -2.86398E-01 | -1.51098E-01 | 8.4745E-01 | -5.58895E+00 | 7.68787E+00 | 1.85468E+00 | -1.64312E+01 | 4.13974E+00 |
| 2 | -10 | 2.89032E-02 | -2.34713E-01 | 3.24935E+00 | -1.22776E+01 | 4.96741E+00 | -2.93827E+01 | 4.01619E+02 | -5.3856E+02 | -6.01732E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table |
| working_distance | distance from the lens to the plate |  | 0.65404 | mm | 0.00262 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to a focal length of 1. The real lens has 7 mm.
- Rays over the whole opening meet within 0.0002 of the back of the plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
