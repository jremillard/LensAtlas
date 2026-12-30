# Laser scanning lens, 2 elements, 166.3 mm, f/25.9

- lens: US5153767A/example-3
- source: US5153767A
- example: Numerical example 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 166.3
- f_number: 25.9
- half_field_deg: 36.8
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Canon, made of two lenses. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 21.6 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.8 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -77.8 | 8.8 | 1.59746 |  |
| 2 | sphere | -68.6 | 35 | air |  |
| 3 | toroid | y: infinity, x: -88.1 | 23.7 | 1.61882 |  |
| 4 | toroid | y: -130.5, x: -27.4 | 161.8328 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 166.3 | mm | 0.665 | printed | data of Numerical example 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The F-number is that along the scan. Across it the patent prints 38.3.
- Check of the scan: at 12.27, 24.53 and 36.8 degrees the beam lands at 35.6, 71.3 and 106.9 mm; the
  focal length times the angle gives 35.6, 71.2 and 106.8 mm.
- Across the scan line the image of the turning mirror lies 173.5 mm behind the lens, with a
  magnification of -2.17. The drum is at 161.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
