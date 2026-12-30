# Color correcting relay for a laser projector, 5 elements

- lens: US6281948B1/figure-6
- source: US6281948B1
- example: Table of paragraph 31 in text.md
- type: relay lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5461
- reading: AI

## Description

Optics by LDT that stand behind an acousto-optic deflector in a laser projector for television
pictures. The deflector bends red, green and blue light by different angles. This group of lenses
undoes the difference, so that the three colors stay together. All beams that leave the pivot point
of the deflector meet again in a second point behind the lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at a distance of 50 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.02
  at the object for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.66 | 2.6 | 1.622 / 63.2 | element 1 |
| 2 | -19.69 | 0.7 | 1.761 / 27.3 | element 2 |
| 3 | 5.09 | 2.5 | 1.622 / 63.2 | element 3 |
| 4 | 58.14 | 29.3 | air |  |
| 5 | -29.85 | 2.5 | 1.4891 / 70.2 | element 4 |
| 6 | 4.09 | 8.6 | air |  |
| 7 | -3878.1 | 2.7 | 1.812 / 25.2 | element 5 |
| 8 | -11.36 | 53.5 | air | to the second focal point |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface |  | 53.5 | mm | 1.4 | printed | table of paragraph 31 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The pivot point lies s = 50 mm in front of the first lens and its image s' = 53.5 mm behind the
  last one. The table gives 54.77 mm, 2.4 % more. The radii are printed with few digits, and the
  beams converge only slowly.
- The group is nearly a telescope: its focal length is calculated as 1340 mm, and its magnification
  for the pivot point as -0.97.
- The table does not name the wavelength. The indices and Abbe numbers are those of known glasses at
  the e line (546.1 nm).
- The table was read by an AI from the text of the patent and traced before it was taken.
