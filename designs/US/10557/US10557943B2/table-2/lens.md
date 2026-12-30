# Lidar receiver lens for long range, 5 elements, 45.0 mm

- lens: US10557943B2/table-2
- source: US10557943B2
- example: Table 2 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.94
- reading: AI

## Description

A fast receiver lens for a lidar in a car by Apple, for infrared light. It images a narrow field
onto a line of light detectors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 940 nm.

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.52775 | 12.62115 | 1.508373 | BK7 |
| 2 | -47.35588 | 5.635905 | 1.777733 | SF6 |
| 3 | infinity | 0.6117068 | air |  |
| 4 | infinity | 2.391139 | air | stop |
| 5 | 30.71983 | 10.29709 | 1.678296 | S-LAL9 |
| 6 | 52.66062 | 20.62353 | air |  |
| 7 | 23.27457 | 6.938469 | 1.777733 | SF6 |
| 8 | 166.2798 | 5.000918 | air |  |
| 9 | -27.73724 | 4.946685 | 1.777733 | SF6 |
| 10 | 139.1987 | 5 | air |  |

Materials are the index at 940 nm of the glass in the remarks.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 5 | mm | 0.05 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table names the glasses only. The indices are those of Schott N-BK7 and SF6 and Ohara S-LAL9
  at 940 nm, inside the band of 900 to 1000 nm that the patent names. The glass names are in the
  remarks.
- Aperture: the text says that this kind of lens may have an entrance pupil of 40 mm and an F-number
  of 1.125 or less.
- Surface 1 of the patent, a plane 25.4 mm in front of the lens, is left out.
- The patent prints no focal length. With these indices the paraxial focus is 0.02 mm behind the
  printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
