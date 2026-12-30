# Fourier inspection lens for patterned wafers, folded, with aspheric plate, 10x, 442.5 nm

- lens: US4806774A/tables-3-and-4
- source: US4806774A
- example: Tables III and IV, in text.md
- type: inspection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.4425
- reading: AI

## Description

The second form of the wafer inspection lens. The light goes through a beam splitter to a mask that
is also a mirror, comes back, and goes on through a thin plate with an aspheric surface and five
more lenses. The mask in the middle blocks the light of the regular pattern, so only defects show in
the image, 10 times larger. Almost perfect on the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are calculated for 442.5 nm from the glass catalogs for the glass names in the
  table; the patent prints only the names.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 28.5039 from surface 1.
- Stop: surface 16.
- Numerical aperture at the object 0.3.
- Field: object heights up to 1.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.8674 | 4.826 | 1.613605 | surface b in the patent |
| 2 | -38.4006 | 2.1198 | air | surface c in the patent |
| 3 | -28.1656 | 9.525 | 1.715683 | surface d in the patent |
| 4 | -38.8061 | 0.5 | air | surface e in the patent |
| 5 | -72.2881 | 11.9413 | 1.844005 | surface f in the patent |
| 6 | -55.4938 | 0.5 | air | surface g in the patent |
| 7 | -635.9805 | 6.985 | 1.844005 | surface h in the patent |
| 8 | -103.2759 | 0.5 | air | surface i in the patent |
| 9 | 88.8919 | 7.2182 | 1.844005 | surface j in the patent |
| 10 | 210.994 | 2.8849 | air | surface k in the patent |
| 11 | infinity | 3 | 1.466149 | quarter-wave plate |
| 12 | infinity | 67.5 | air | quarter-wave plate |
| 13 | infinity | 3 | 1.466149 | quarter-wave plate |
| 14 | infinity | 0 | air | quarter-wave plate |
| 15 | infinity | 5 | 1.466149 | spatial filter |
| 16 | infinity | 5 | 1.466149 | stop, mirror side of the spatial filter, unfolded |
| 17 | infinity | 0 | air | spatial filter |
| 18 | infinity | 3 | 1.466149 | quarter-wave plate |
| 19 | infinity | 34 | air | quarter-wave plate |
| 20 | infinity | 5 | 1.526025 | beam splitter plate |
| 21 | infinity | 34.3 | air | beam splitter plate |
| 22 | infinity | 5 | 1.746868 | aspheric corrector plate |
| 23 | infinity | 1.5 | air | aspheric corrector plate |
| 24 | 44.764 | 5.08 | 1.844005 | surface bb in the patent |
| 25 | 50.2426 | 9.2819 | air | surface cc in the patent |
| 26 | -47.1953 | 3.81 | 1.466149 | surface dd in the patent |
| 27 | -80.9227 | 123.9232 | air | surface ee in the patent |
| 28 | -72.3297 | 6.35 | 1.844005 | surface ff in the patent |
| 29 | -61.963 | 311.8775 | air | surface gg in the patent |
| 30 | 43.6306 | 5.08 | 1.466149 | surface hh in the patent |
| 31 | 49.534 | 13.3624 | air | surface ii in the patent |
| 32 | -36.1991 | 5.08 | 1.844005 | surface jj in the patent |
| 33 | -42.2545 | 275.6579 | air | surface kk in the patent |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | -7.37706E-07 | -5.25329E-10 | 5.10552E-13 | -1.14906E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -10 |  | 0.06 | printed | tenfold magnification |
| f1 | focal length | of the first lens section, surfaces 1 to 10 | 60 | mm | 0.12 | printed | the design values are the same as for the first system |
| f2 | focal length | of the second lens section, surfaces 24 to 33 | 600 | mm | 1.2 | printed | the design values are the same as for the first system |
| bf | image distance |  | 275.6579 | mm | 4 | printed | last distance of table IV |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The system is folded at a beam splitter plate at 45 degrees and at the spatial filter, which
  reflects the light on its back. It is unfolded here: the spatial filter and one quarter-wave plate
  stand twice in the way of the light, and the beam splitter plate stands upright. The light is
  parallel there, so this changes nothing on the axis.
- The image lies 279.1 behind the last surface, printed is 275.6579. That is 0.03 mm on the side of
  the wafer.
- The path difference on the axis is 0.15 waves, without the aspheric plate it would be 38 waves.
  This proves the sign and the powers of the aspheric terms.
- The aperture is calculated: the text asks for a light cone of 15 to 20 degrees, 0.3 is the sine of
  17.5 degrees.
- The aspheric term C is printed without its name in front.
- The table was read by an AI from the text of the patent and traced before it was taken.
