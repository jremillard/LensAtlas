# Blu-ray type disc lens with corrector, 4 elements, NA 0.85, 410 nm

- lens: US7038995B2/table-6
- source: US7038995B2
- example: Table 6, FIG. 14
- type: optical disc lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.85
- wavelength_um: 0.41
- reading: AI

## Description

An objective lens for optical discs with a blue laser, and in front of it a corrector of two
aspheric lenses. The corrector lets parallel light out as parallel light. Moving its parts changes
the spherical aberration, so the same objective can read layers at different depths. By Sharp, from
the patent "Optical pickup for optically reading/writing data including convergent and aberration
correction optical systems".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 410 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter 1.067.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.97723 | 1 | 1.7272 / 31.2 | S1 in the patent, nd = 1.68893, asphere |
| 2 | 4.10804 | 5.498 | air | S2 in the patent, asphere |
| 3 | -8.28963 | 1.5 | 1.60449 / 61.3 | S3 in the patent, nd = 1.58913, asphere |
| 4 | -3.98941 | 5 | air | S4 in the patent, asphere |
| 5 | infinity | 0 | air | stop, STO in the patent |
| 6 | 1.44232 | 1.143 | 1.76781 / 49.3 | S5 in the patent, nd = 1.74330, asphere |
| 7 | infinity | 1.199 | 1.80304 / 27.5 | S6 in the patent, nd = 1.75520 |
| 8 | -6.92233 | 0.47 | air | S7 in the patent, asphere |
| 9 | infinity | 0.1 | 1.62 / 29.9 | S8 in the patent, nd = 1.585, cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -324.946662 | 4.47672E-02 | 9.57027E-03 | 1.13985E-02 | -8.67886E-03 | 1.80116E-03 | 0 | 0 | 0 | 0 |
| 2 | 0 | -4.9029E-03 | 4.04106E-03 | 2.53524E-02 | 1.04942E-02 | 7.2269E-03 | -4.36589E-11 | -1.87935E-11 | -8.24192E-12 | 0 |
| 3 | 0 | -1.49581E-04 | -3.48942E-05 | 3.23753E-04 | 5.65503E-05 | 0 | 0 | 0 | 0 | 0 |
| 4 | -0.439915 | 1.11554E-03 | 3.38402E-04 | 5.16269E-05 | -4.97864E-06 | 5.48935E-05 | -1.19397E-05 | 0 | 0 | 0 |
| 6 | -0.532727 | 3.78419E-03 | 1.27353E-03 | 1.59295E-03 | -3.38359E-03 | 2.44551E-03 | -6.45421E-04 | -9.09806E-05 | 4.2038E-05 | -4.80973E-08 |
| 8 | 0 | 2.6739E-01 | -5.65493E-01 | 5.61032E-01 | -2.30571E-01 | 1.54731E-02 | 1.19854E-15 | 2.10943E-15 | 6.62246E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| objective | focal length of the objective lens | surfaces 6 to 8 alone | 1.763 | mm | 0.00705 | printed | text after Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indexes of the glasses at the d line (in the remarks here) and tells the
  index of the objective at 410 nm in the text. The other glasses are N-SF8, N-SK5 by their numbers,
  so the indexes at 410 nm are those of the Schott catalog.
- The index of the cover layer at 410 nm is not printed. 1.62 is the usual value for a plastic with
  nd = 1.585 (polycarbonate).
- Aperture: the text gives a beam of 3 mm diameter at the objective. The entrance pupil here is what
  makes 3 mm at the stop, calculated.
- Check: at 410 nm the path difference on the axis is 0.0493 waves with the printed distances, and
  the corrector alone gives out parallel light. So the whole table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
