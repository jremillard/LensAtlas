# Endoscope objective with two magnifications, embodiment 7

- lens: US6943959B2/embodiment-7
- source: US6943959B2
- example: Embodiment 7 in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.4088
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Corporation from the patent "Objective optical system". It has 10
elements with spherical surfaces only. The focal length is 1 to 1.4088 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 4.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d8 | d15 | d20 |
|---|---|---|---|---|---|
| 1 | 1 | 12.9 | 1.869 | 0.925 | 0.02440949 |
| 2 | 1.4088 | 1.7 | 0.35 | 2.445 | 0.05578625 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2798 | 1.883 / 40.76 | element 1 |
| 2 | 1.0493 | 0.5456 | air |  |
| 3 | infinity | 2.6232 | 1.8061 / 40.92 | element 2 |
| 4 | infinity | 0.3848 | air | stop |
| 5 | -1.2304 | 0.5774 | 1.69895 / 30.13 | element 3 |
| 6 | -1.3925 | 0.0962 | air |  |
| 7 | infinity | 0.5774 | 1.515 / 75 | element 4 |
| 8 | infinity | d8 | air |  |
| 9 | 3.3268 | 0.7217 | 1.755 / 52.32 | element 5 |
| 10 | -10.9735 | 0.0962 | air |  |
| 11 | -42.8474 | 0.6736 | 1.755 / 52.32 | element 6 |
| 12 | -2.922 | 0.5596 | air |  |
| 13 | -1.6054 | 0.2798 | 1.7552 / 27.51 | element 7 |
| 14 | -4.4014 | 0.1749 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | infinity | 0.4337 | 1.514 / 75 | element 8 |
| 17 | infinity | 1.339 | air |  |
| 18 | infinity | 0.5596 | 1.51633 / 64.14 | element 9 |
| 19 | infinity | 0.5596 | 1.52 / 64.1 | element 10 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 1.4088 | mm | 0.00564 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text of the table has the indices of surfaces 9 to 20 one row too high, so that glass and air
  are exchanged. They were moved to their surfaces. The radius of surface 12 is printed as 2.922 and
  was read as -2.922. With both the printed focal lengths, 1.000 and 1.4088, follow to 0.02 %
  (1.0001 and 1.4086), and so does the focal length of the moving group.
- All lengths are given for a focal length of 1 at the wide position; the patent prints no scale.
  The object distances are those of the table (D0).
- Stop: the text says that the diaphragm stands behind the prism. The patent also prints its
  distance from surface 2 with the prism counted as air, D_A = 1.998. That is the rear face of the
  prism, surface 4 (calculated 1.998).
- The table was read by an AI from the text of the patent and traced before it was taken.
