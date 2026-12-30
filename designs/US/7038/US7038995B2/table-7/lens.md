# Blu-ray type disc lens with corrector, 3 elements, NA 0.75, 410 nm

- lens: US7038995B2/table-7
- source: US7038995B2
- example: Table 7, FIG. 15
- type: optical disc lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.75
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
- Entrance pupil diameter 1.6443.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.43233 | 1 | 1.52957 / 64.2 | S1 in the patent, nd = 1.51680, asphere |
| 2 | 4.96737 | 3.98 | air | S2 in the patent |
| 3 | -37.75778 | 1 | 1.52957 / 64.2 | S3 in the patent, nd = 1.51680 |
| 4 | -5.07138 | 5 | air | S4 in the patent, asphere |
| 5 | infinity | 0 | air | stop, STO in the patent |
| 6 | 1.56624 | 2 | 1.7678 / 49.3 | S5 in the patent, nd = 1.74330, asphere |
| 7 | -34.98172 | 0.83 | air | S6 in the patent, asphere |
| 8 | infinity | 0.1 | 1.62 / 29.9 | S7 in the patent, nd = 1.585, cover layer of the disc |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -6.092373 | 1.64522E-03 | 1.65341E-03 | 2.37202E-03 | -8.31718E-04 | 0 | 0 | 0 | 0 | 0 |
| 4 | -0.107492 | 1.13991E-04 | 7.56886E-05 | 9.61254E-07 | 4.53347E-06 | 0 | 0 | 0 | 0 | 0 |
| 6 | -0.521909 | 6.73002E-03 | -2.02369E-03 | 3.11717E-03 | -3.75929E-03 | 2.04709E-03 | -6.48953E-04 | 2.72102E-05 | 7.44195E-05 | -2.07786E-05 |
| 7 | 0 | 1.5069E-01 | -3.91056E-01 | 5.23649E-01 | -3.54349E-01 | 9.18488E-02 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| objective | focal length of the objective lens | surfaces 6 to 7 alone | 2 | mm | 0.008 | printed | text after Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indexes of the glasses at the d line (in the remarks here) and tells the
  index of the objective at 410 nm in the text. The other glasses are N-BK7 by their numbers, so the
  indexes at 410 nm are those of the Schott catalog.
- The index of the cover layer at 410 nm is not printed. 1.62 is the usual value for a plastic with
  nd = 1.585 (polycarbonate).
- Aperture: the text gives a beam of 3 mm diameter at the objective. The entrance pupil here is what
  makes 3 mm at the stop, calculated.
- Check: at 410 nm the path difference on the axis is 0.0207 waves with the printed distances, and
  the corrector alone gives out parallel light. So the whole table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
