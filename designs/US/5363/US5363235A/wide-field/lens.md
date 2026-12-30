# US5363235A, wide field: folded infrared telescope with a diffractive lens

- lens: US5363235A/wide-field
- source: US5363235A
- example: Table 1, in text.md
- type: infrared telescope
- elements: 11
- surfaces: sphere, conic, even asphere, diffractive, mirror, tilted and decentered
- materials: germanium, silicon
- configurations: 1
- object: infinity
- focal_length_mm: 223.718
- f_number: 6.29
- wavelength_um: 4
- reading: AI

## Description

An infrared camera telescope for a turret under an airplane. Three curved mirrors, of which only a
part beside the axis is used, make a narrow parallel beam; flat mirrors fold it, and silicon and
germanium lenses make the picture on a detector. The back of the germanium lens has a pattern of
fine rings that bends light by diffraction and cancels the color error of the lenses. Two extra
lenses are in the light path here, which makes the field 2.5 times wider.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives a list of distances, shifts and tilts from surface to surface. The shifts,
  tilts and distances here were calculated from it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Diffractive surface: φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰, the optical path added in mm
  at 4 um, first order. A negative C2 focuses.
- Index numbers are at 4 um. The Abbe number is (n - 1) divided by the difference of the index at
  3.4 and 4.8 um.

## System

- Object at infinity.
- Stop: surface 1, diameter 35.56.
- Fields, field angle in deg as (x, y): (0, 0), (0, 1.67), (0, -1.67), (1.67, 0).
- Wavelengths: 4 um. The main one is 4 um.
- Image: surface 43, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 187.354718 | air | stop, entrance pupil, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | conic | -227.599748 | -88.589612 | mirror | primary mirror, surface 2 in the patent |
| 4 | conic | -81.530952 | 54.249828 | mirror | secondary mirror, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | -61.0607127 | mirror | flat folding mirror, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | conic | 149.096476 | 102.658418 | mirror | tertiary mirror, surface 6 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | -68.2499465 | mirror | flat folding mirror, surface 8 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity | 23.3486659 | mirror | flat folding mirror, surface 12 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity | 3.048 | 4.024359 / 175.2 | tilted plate, surface 14 in the patent |
| 15 | sphere | infinity | 16.1640007 | air | surface 15 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | 710.93838 | 5.08 | 4.024359 / 175.2 | surface 17 in the patent |
| 18 | sphere | 3574.9992 | 45.72 | air | surface 18 in the patent |
| 19 | even asphere | 1696.67682 | 9.6946974 | 3.425444 / 383.6 | surface 19 in the patent |
| 20 | sphere | -473.99956 | 44.45 | air | surface 20 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | infinity | -55.0040687 | mirror | flat folding mirror, surface 21 in the patent |
| 23 | coordinate break |  | 0 |  |  |
| 24 | sphere | infinity | 67.8661304 | mirror | flat folding mirror, surface 23 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | sphere | -933.27982 | 2.54 | 3.425444 / 383.6 | surface 25 in the patent |
| 27 | sphere | 588.51546 | 32.512 | air | surface 26 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | -30.5876504 | mirror | flat folding mirror, surface 27 in the patent |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | -1202.79922 | -11.3104676 | 3.425444 / 383.6 | surface 29 in the patent |
| 32 | sphere | 465.52104 | -32.258 | air | surface 30 in the patent |
| 33 | coordinate break |  | 0 |  |  |
| 34 | sphere | infinity | 42.2504886 | mirror | flat folding mirror, surface 31 in the patent |
| 35 | coordinate break |  | 0 |  |  |
| 36 | sphere | 128.501902 | 12.9262632 | 4.024359 / 175.2 | surface 33 in the patent |
| 37 | even asphere | 172.909484 | 17.7817018 | air | diffractive, surface 34 in the patent |
| 38 | sphere | infinity | 1.2926263 | 4.024359 / 175.2 | window, surface 35 in the patent |
| 39 | sphere | infinity | 41.402 | air | surface 36 in the patent |
| 40 | coordinate break |  | 0 |  |  |
| 41 | sphere | infinity | -39.1111707 | mirror | flat folding mirror, surface 37 in the patent |
| 42 | coordinate break |  | 0 |  |  |
| 43 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.008 | 0 | 0 | 0 | 0 |
| 4 | -5.154 | 0 | 0 | 0 | 0 |
| 8 | -1 | 0 | 0 | 0 | 0 |
| 19 | 0 | -2.409584E-08 | 7.375137E-12 | 4.031632E-14 | -6.731031E-17 |
| 37 | -20.042 | 5.050935E-07 | -1.590197E-10 | 1.360703E-13 | 3.534814E-14 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 37 | -1.774078E-04 | 1.023681E-06 | -1.362333E-08 | 6.516001E-11 | -1.095946E-13 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 79.756 | 0 | 0 | 0 | decenter first |
| 5 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 7 | 0 | 61.0607127 | 45 | 0 | 0 | decenter first |
| 9 | 0 | 19.9571356 | 45 | 0 | 0 | decenter first |
| 11 | 0 | 68.2499465 | 90 | 0 | 0 | decenter first |
| 13 | 0 | -23.3486659 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -16.7090237 | 45 | 0 | 0 | decenter first |
| 21 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 23 | 0 | -55.0040687 | -90 | 0 | 0 | decenter first |
| 25 | 0 | 67.8661304 | -45 | 0 | 0 | decenter first |
| 28 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 30 | 0 | 30.5876504 | 45 | 0 | 0 | decenter first |
| 33 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 35 | 0 | -42.2504886 | 45 | 0 | 0 | decenter first |
| 40 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 42 | 0 | -39.1111707 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_mirrors_and_lenses | focal length without the diffractive surface | thin bundle around the middle ray | 223.718 | mm | 1.12 | printed | table, EFL |
| h | image height | field (0, 1.67) | 6.2437 | mm | 0.08 | printed | table, GIH |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The tables are in inches; all lengths here are in mm.
- Diffractive surface: the patent gives no formula. It prints numbers 4, 11, 22, 23 and 24 of a
  list called ZERN (28.6141, -106.522, 914.588, -2822.22, 3062.43) for surface 34. Read as waves
  of 4 um for r², r⁴, r⁶, r⁸ and r¹⁰, with r in inches and a minus sign, they shrink the blur on
  the axis from 250 um to about 11 um in both tables, so this reading is right.
- The printed focal length leaves the diffractive surface out. With it the focal length is 4 %
  shorter.
- The beam enters 79.756 mm (3.14 inch) below the axis of the mirrors. The patent gives this as
  the shift of the opening of the primary mirror. With it the middle ray meets the middle of every
  lens within 0.03 mm.
- Stop: the entrance pupil is taken at surface 1 of the table. The bundles of all fields cross
  again near the window in front of the detector, where the cold stop is. Its diameter is the
  printed focal length divided by the printed F-number.
- The sign of the tilts is the one that leads the beam through the middle of all lenses.
- Flat dummy surfaces in air are left out.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
