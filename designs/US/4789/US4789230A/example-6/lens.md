# Laser scanning lens, 2 elements, 100 mm

- lens: US4789230A/example-6
- source: US4789230A
- example: Example 6, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- half_field_deg: 44
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Fuji Xerox, made of two lenses. The table runs from the
turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The refractive index is that at 780 nm, as printed.

## System

- Object at infinity.
- Stop: 8.57 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 44 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.307 | 8.57 | 1.51 |  |
| 2 | -35.728 | 4.29 | air |  |
| 3 | infinity | 10.71 | 1.71 |  |
| 4 | -84.524 | 107.1427 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | data of Example 6, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- Radius 1 is printed as -35.907. That gives a focal length of 98.13 mm instead of the printed 100.
  With -35.307 the focal length is 100.00 mm and the power of the first lens 0.001, as printed.
- Check of the scan: at 14.67, 29.33 and 44 degrees the beam lands at 25.7, 51.5 and 77.2 mm; the
  focal length times the angle gives 25.6, 51.2 and 76.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
