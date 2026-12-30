# Blu-ray type disc lens with corrector, 4 elements, NA 0.85, 410 nm

- lens: US7038995B2/table-5
- source: US7038995B2
- example: Table 5, FIG. 13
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

An objective lens for optical discs with a blue laser, and in front of it a corrector of an aspheric
lens and a cemented pair. The corrector lets parallel light out as parallel light. Moving its parts
changes the spherical aberration, so the same objective can read layers at different depths. By
Sharp, from the patent "Optical pickup for optically reading/writing data including convergent and
aberration correction optical systems".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 410 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter 1.6437.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -69.45929 | 1 | 1.52957 / 64.2 | S1 in the patent, nd = 1.51680, asphere |
| 2 | 3.34632 | 3.49 | air | S2 in the patent |
| 3 | 23.48087 | 1 | 1.80304 / 27.5 | S3 in the patent, nd = 1.75520 |
| 4 | 6.70534 | 1.5 | 1.52957 / 64.2 | S4 in the patent, nd = 1.51680 |
| 5 | -5.37954 | 5 | air | S5 in the patent |
| 6 | infinity | 0 | air | stop, STO in the patent |
| 7 | 1.4792 | 2.3 | 1.852 / 37.0 | S6 in the patent, nd = 1.81474, asphere |
| 8 | 28.0979 | 0.44 | air | S7 in the patent, asphere |
| 9 | infinity | 0.1 | 1.62 / 29.9 | S8 in the patent, nd = 1.585, cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -133.362033 | 6.97609E-03 | 6.63479E-04 | -6.66027E-04 | 3.19109E-04 | 0 | 0 | 0 | 0 | 0 |
| 7 | -0.4868 | 3.6861E-03 | -1.31835E-04 | 1.88556E-03 | -3.09584E-03 | 2.19847E-03 | -5.88395E-04 | -8.40131E-05 | 4.34856E-05 | -1.46533E-06 |
| 8 | 0 | 1.03679E-01 | -1.90848E-01 | -9.26785E-02 | 2.87996E-01 | 1.95929E-01 | -3.93015E-01 | -2.08769E-04 | 5.68055E-02 | -1.1778E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| objective | focal length of the objective lens | surfaces 7 to 8 alone | 1.7625 | mm | 0.00705 | printed | text after Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indexes of the glasses at the d line (in the remarks here) and tells the
  index of the objective at 410 nm in the text. The other glasses are N-BK7, SF4 by their numbers,
  so the indexes at 410 nm are those of the Schott catalog.
- The index of the cover layer at 410 nm is not printed. 1.62 is the usual value for a plastic with
  nd = 1.585 (polycarbonate).
- Aperture: the text gives a beam of 3 mm diameter at the objective. The entrance pupil here is what
  makes 3 mm at the stop, calculated.
- Check: at 410 nm the path difference on the axis is 0.0204 waves with the printed distances, and
  the corrector alone gives out parallel light. So the whole table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
