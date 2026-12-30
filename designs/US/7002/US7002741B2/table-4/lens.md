# Relay for a rigid endoscope made from glass balls, 1:1

- lens: US7002741B2/table-4
- source: US7002741B2
- example: Table 4 (FIG. 3), in text.md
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

- Object at a distance of 7.286 from surface 1, in a medium 1.51680 / 64.1.
- Stop: 2.943 behind surface 3, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.286 | 9.88 | air | surface I |
| 2 | 11.8 | 3 | 1.85025 / 32.2 | surface II, LaSF9 |
| 3 | 2.943 | 5.886 | 1.8084 / 40.6 | surface III |
| 4 | -2.943 | 3 | 1.85025 / 32.2 | surface IV, LaSF9 |
| 5 | -11.8 | 9.88 | air | surface V |
| 6 | 7.286 | 7.286 | 1.51680 / 64.1 | surface VI, BK7 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance in the last glass |  | 7.286 | mm | 0.05 | printed | table, by symmetry |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object lies on the flat front of the first half ball and the image on the flat end of the last
  one, both in glass.
- The patent prints the indexes with two decimals. With these the image is off by 2 to 4 %. The
  index and the Abbe number together name known Schott glasses (BK7, LaSF9, LaSFN43). Their catalog
  indexes at the d line are used here, and the image falls where the table has it.
- No glass with the index 1.81 and the Abbe number 40.6 fits exactly. The index 1.8084 was
  calculated: it puts the image at the right place in both table 4 and table 6.
- The stop is not given. The middle of the triplet is taken, because the system is symmetric.
- The table was read by an AI from the text of the patent and traced before it was taken.
