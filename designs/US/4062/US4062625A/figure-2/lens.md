# Mirror lens for a copying machine, 191.6 mm F/5, 1:1

- lens: US4062625A/figure-2
- source: US4062625A
- example: Table in the text (7) to (11), FIG. 2, in text.md
- type: copying lens
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 191.61
- f_number: 5.03
- half_field_deg: 25.34
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A half lens with a mirror at its end, for copying a page at its own size, by Bell & Howell. The
light goes in, is reflected by the mirror and comes back through the same lenses, so two lenses do
the work of four. One is plastic with aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints inches, here changed to mm. It counts convex surfaces as positive.
- The aspheric formula of the patent is the sphere plus (A H⁴ + B H⁶ + C H⁸ + D H¹⁰) / sqrt(1 -
  H²/R²). It is written here as a plain series up to r²⁰.

## System

- Object at a distance of 334.5056 from surface 1.
- Stop: surface 7, the mirror.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.34 degrees.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5.969 | 1.522/59.5 | glass plate |
| 2 | sphere | infinity | 0.254 | air |  |
| 3 | sphere | 59.6646 | 10.27684 | 1.522/59.5 |  |
| 4 | sphere | 160.6804 | 0.254 | air |  |
| 5 | even asphere | 64.056006 | 8.12038 | 1.592/30.4 | plastic |
| 6 | even asphere | 43.758104 | 22.77364 | air |  |
| 7 | sphere | -1420.90394 | -22.77364 | mirror | stop |
| 8 | even asphere | 43.758104 | -8.12038 | 1.592/30.4 | way back |
| 9 | even asphere | 64.056006 | -0.254 | air |  |
| 10 | sphere | 160.6804 | -10.27684 | 1.522/59.5 |  |
| 11 | sphere | 59.6646 | -0.254 | air |  |
| 12 | sphere | infinity | -5.969 | 1.522/59.5 |  |
| 13 | sphere | infinity | -334.5055 | air |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -2.920944E-07 | 8.424988E-11 | -2.455554E-14 | -4.689589E-19 | -2.034898E-22 | -4.575145E-26 | 3.638837E-30 | -4.823551E-33 | 4.574763E-37 |
| 6 | 0 | -3.274931E-07 | 1.556604E-10 | -5.175493E-14 | -1.120906E-17 | -4.257388E-21 | -1.85022E-24 | 6.496426E-28 | -7.784723E-31 | -8.208978E-37 |
| 8 | 0 | -3.274931E-07 | 1.556604E-10 | -5.175493E-14 | -1.120906E-17 | -4.257388E-21 | -1.85022E-24 | 6.496426E-28 | -7.784723E-31 | -8.208978E-37 |
| 9 | 0 | -2.920944E-07 | 8.424988E-11 | -2.455554E-14 | -4.689589E-19 | -2.034898E-22 | -4.575145E-26 | 3.638837E-30 | -4.823551E-33 | 4.574763E-37 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | text: one-to-one ratio |

## Printed but not compared

- Focal length 7.5436 inches (191.61 mm): the table gives 192.5 mm, 0.5 % more. No single changed
  number gives both this and the printed image distance. The aspheric terms are right: with them the
  light meets on the axis within 0.4 wavelengths.

## Notes

- The radius of surfaces 6 and 8 is printed as 1.72278 and as 1.72276 inches. The second one belongs
  to the printed curvature 0.58047 and is used.
- The distance to the mirror is printed as .8906 on the way in and .8966 on the way back. It must be
  the same; .8966 is used. The focal length changes by 0.03 % only.
- Object distance and last thickness: calculated for the magnification 1:1 of the text. The patent
  prints 13.3206 inches (338.35 mm) for the image distance; the paraxial value is 334.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
