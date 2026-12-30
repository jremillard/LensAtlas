# Laser scanning lens, 2 elements, 166.1 mm, f/26.2

- lens: US5153767A/example-2
- source: US5153767A
- example: Numerical example 2, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 166.1
- f_number: 26.2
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
- Stop: 41.6 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.8 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -182.7 | 10.5 | 1.59746 |  |
| 2 | sphere | -109.5 | 25.4 | air |  |
| 3 | toroid | y: infinity, x: -84.2 | 23.5 | 1.61882 |  |
| 4 | toroid | y: -154.8, x: -28.9 | 154.4288 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 166.1 | mm | 0.664 | printed | data of Numerical example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The F-number is that along the scan. Across it the patent prints 31.8.
- Check of the scan: at 12.27, 24.53 and 36.8 degrees the beam lands at 35.6, 71.2 and 106.7 mm; the
  focal length times the angle gives 35.6, 71.1 and 106.7 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -1.77: the
  image lies 161.8 mm behind the lens, the drum 154.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
