# Relay for a rigid endoscope made from glass balls, 1:1

- lens: US7002741B2/table-5
- source: US7002741B2
- example: Table 5 (FIG. 4), in text.md
- type: relay
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A relay that carries the picture through the tube of a rigid endoscope. The rod lenses at its ends
are made from glass balls with their sides ground off, which is cheap. A cemented triplet in the
middle corrects the errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 5.309 from surface 1, in a medium 1.62004 / 36.4.
- Stop: 1.2 behind surface 3, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.309 | 6.89 | air | surface I |
| 2 | 6.923 | 1.2 | 1.64050 / 60.1 | surface II, LaK21 |
| 3 | -1.693 | 2.4 | 1.65844 / 50.9 | surface III, SSKN5 |
| 4 | 1.693 | 1.2 | 1.64050 / 60.1 | surface IV, LaK21 |
| 5 | -6.923 | 6.89 | air | surface V |
| 6 | 5.309 | 5.309 | 1.62004 / 36.4 | surface VI, F2 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance in the last glass |  | 5.309 | mm | 0.05 | printed | table, by symmetry |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object lies on the flat front of the first half ball and the image on the flat end of the last
  one, both in glass.
- The patent prints the indexes with two decimals. With these the image is off by 2 to 4 %. The
  index and the Abbe number together name known Schott glasses (F2, LaK21, SSKN5). Their catalog
  indexes at the d line are used here, and the image falls where the table has it.
- The Abbe number of the last lens of the triplet is printed as 50.1, that of the first one as 60.1.
  The system is symmetric, so 60.1 is meant.
- The stop is not given. The middle of the triplet is taken, because the system is symmetric.
- The table was read by an AI from the text of the patent and traced before it was taken.
