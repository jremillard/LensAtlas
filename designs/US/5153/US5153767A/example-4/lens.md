# Laser scanning lens, 2 elements, 170.3 mm, f/26.5

- lens: US5153767A/example-4
- source: US5153767A
- example: Numerical example 4, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 170.3
- f_number: 26.5
- half_field_deg: 36.4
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
- Stop: 29.2 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.4 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: -111.7, x: infinity | 16 | 1.51315 |  |
| 2 | toroid | y: -90.6, x: infinity | 20.6 | air |  |
| 3 | toroid | y: infinity, x: -80.4 | 22.8 | 1.60312 |  |
| 4 | toroid | y: -132.7, x: -25.4 | 169.8458 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 170.3 | mm | 0.8 | printed | data of Numerical example 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The F-number is that along the scan. Across it the patent prints 46.
- The printed focal length is 170.3 mm; the table gives 169.55 mm (0.44 % less). No single changed
  digit explains it, so the table stays as printed.
- Check of the scan: at 12.13, 24.27 and 36.4 degrees the beam lands at 35.9, 71.9 and 107.7 mm; the
  focal length times the angle gives 35.9, 71.8 and 107.7 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -2.12: the
  image lies 171.9 mm behind the lens, the drum 169.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
