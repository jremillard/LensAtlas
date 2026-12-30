# Mirror and lens system for lithography at 193 nm, 4 times smaller, NA 0.6

- lens: US5815310A/embodiment-3
- source: US5815310A
- example: Tables 3 and 3A, FIG. 3, in text.md
- type: lithography, mirrors and lenses
- elements: 9
- surfaces: sphere, even asphere, mirror
- materials: fused silica, index calculated
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- object_field_mm: 124
- wavelength_um: 0.1933
- reading: AI

## Description

A system for step-and-scan machines that print computer chips with light of 193 nm, by David M.
Williamson at SVG Lithography Systems. Six aspheric mirrors around one axis image a ring-shaped part
of the mask onto the wafer. Three weak lenses of fused silica correct what the mirrors leave over:
one behind the mask, one in front of the second mirror, which the light passes twice, and one in
front of the wafer. The first and the last can also seal the system.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 193.3 nm, see the notes.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 363.7117 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.15.
- Field: object heights up to 124.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 528.5985 | 30 | SiO2 | element R1, front |
| 2 | sphere | 560.6353 | 249.7508 | air | element R1, back |
| 3 | even asphere | -488.9712534 | -209.7508 | mirror | mirror M1, concave |
| 4 | sphere | -83.4955 | -15 | SiO2 | element R2, front |
| 5 | sphere | -75.5672 | -11.615 | air | element R2, back |
| 6 | even asphere | -181.1131577 | 11.615 | mirror | mirror M2, convex, stop |
| 7 | sphere | -75.5672 | 15 | SiO2 | element R2, back, second pass |
| 8 | sphere | -83.4955 | 407.8622 | air | element R2, front, second pass |
| 9 | even asphere | -1860.845941 | -635.1022 | mirror | mirror M3, concave |
| 10 | even asphere | 980.545968 | 707.6022 | mirror | mirror M4, concave |
| 11 | even asphere | 257.8788434 | -134.7903 | mirror | mirror M5, convex |
| 12 | even asphere | 174.9934377 | 134.7903 | mirror | mirror M6, concave |
| 13 | even asphere | 257.8788434 | 17.5 | SiO2 | element R3, front |
| 14 | even asphere | 356.2408045 | 10 | air | element R3, back |
| 15 | sphere | infinity |  |  | image |

A mirror sends the light back into the material in front of it. Index at 193.3 nm: SiO2 (fused
silica) 1.560326.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.33031E-10 | -2.45108E-16 | 1.19279E-20 | 7.03022E-26 | 0 | 0 |
| 6 | 0 | -3.13911E-09 | 5.791E-12 | -7.42414E-16 | 1.18359E-18 | -2.35686E-22 | 0 |
| 9 | 0 | 1.97475E-10 | -1.92949E-16 | -1.05508E-21 | 3.23255E-27 | 0 | 0 |
| 10 | 0 | -1.51028E-11 | -2.24413E-18 | -3.43794E-23 | -1.20284E-28 | 0 | 0 |
| 11 | 0 | 1.19897E-07 | 1.63739E-11 | 1.80437E-15 | -5.45296E-19 | 2.19063E-22 | -2.90311E-26 |
| 12 | 0 | 2.26163E-09 | 8.71431E-14 | 5.66545E-19 | 3.51393E-22 | -1.62403E-26 | 7.29705E-31 |
| 13 | 0 | 1.19897E-07 | 1.63739E-11 | 1.80437E-15 | -5.45296E-19 | 2.19063E-22 | -2.90311E-26 |
| 14 | 0 | -2.73857E-08 | 3.40519E-10 | -6.15022E-14 | -1.29049E-17 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.25 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names silica and prints no index. 1.560326 is that of fused silica at 193.3 nm. The
  result hardly depends on the last digits.
- Traced in three dimensions from the ring field at 30 mm on the wafer, at NA 0.6: magnification
  0.25001, wave error 70 nm rms, 91 nm rms at the outer edge. The light meets mask and wafer at
  right angles within 0.08 degrees. The curvatures are printed with 8 decimals; on mirror M4, where
  the light is 370 mm from the axis, the last digit stands for 0.3 micrometers.
- Term A10 is printed as -5.45296E-19 for mirror M5 and as -5.46296E-19 for the front of lens R3,
  with all other numbers equal. The text says that the mirror may be formed on the lens, so one of
  the two is probably a misprint. Both stay as printed.
- Only a ring of the field is used: object heights 116 to 124.
- The patent prints curvatures. The radii are 1 divided by them.
- The table has rows without a surface that only print a beam diameter. Their spaces were added to
  the next ones. The light uses a ring around the axis, so mirrors are cut off on one side to let it
  pass.
- The table was read by an AI from the text of the patent and traced before it was taken.
