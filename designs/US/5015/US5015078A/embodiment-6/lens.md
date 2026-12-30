# Single aspheric lens for optical discs, NA 0.35, center thickness 0.71514 f, embodiment 6

- lens: US5015078A/embodiment-6
- source: US5015078A
- example: Embodiment 6, in text.md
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
| 1 | 0.682175 | 0.71514 | 1.57532 | asphere |
| 2 | -2.26672 | 0.60295 | air | asphere |
| 3 | infinity | 0.02143 | 1.50974 | cover plate of the disc |
| 4 | infinity | 0 | air |  |

Materials are index at 830 nm.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.36446E-03 | -2.95418E-01 | -6.12657E-02 | 8.3697E-01 | -5.46406E+00 | 8.43295E+00 | -2.13131E+00 | -1.14111E+01 | 4.13619E+00 |
| 2 | -14.1929 | 3.48641E-02 | -2.98386E-01 | 3.01874E+00 | -1.04499E+01 | 4.02651E-01 | 2.1995E+01 | 1.1613E+02 | -1.2983E+02 | -6.01215E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | table |
| working_distance | distance from the lens to the plate |  | 0.60295 | mm | 0.00241 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to a focal length of 1. The real lens has 7 mm.
- Rays over the whole opening meet within 0.0002 of the back of the plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
