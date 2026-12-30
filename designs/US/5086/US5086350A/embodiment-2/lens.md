# Laser scanning lens, 3 elements, 99.8 mm

- lens: US5086350A/embodiment-2
- source: US5086350A
- example: Second embodiment, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.8
- half_field_deg: 45
- wavelength_um: 0.68
- reading: AI

## Description

An f-theta lens for a laser printer, by Nishihata, made of three lenses. The table runs from the
turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent prints d-line indices but means the focal length at 680 nm. The indices here are those
  at 680 nm, calculated from the printed index and Abbe number.

## System

- Object at infinity.
- Stop: 11.761 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -99.742 | 12.06 | 1.45446 |  |
| 2 | -23.777 | 5.408 | 1.79611 |  |
| 3 | -40.256 | 0.987 | air |  |
| 4 | -228.286 | 19.711 | 1.45446 |  |
| 5 | -49.944 | 109.068 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.8 | mm | 0.399 | printed | data of Second embodiment, in text.md |
| bf | paraxial image from the last surface |  | 109.068 | mm | 0.436 | printed | data of Second embodiment, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent prints the d-line numbers 1.4565/90.8, 1.80518/25.5, 1.4565/90.8.
- Check of the scan: at 15, 30 and 45 degrees the beam lands at 26.2, 52.4 and 78.5 mm; the focal
  length times the angle gives 26.2, 52.4 and 78.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
