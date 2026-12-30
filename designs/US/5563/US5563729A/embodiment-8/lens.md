# Laser scanning lens, 1 element, 295.564 mm

- lens: US5563729A/embodiment-8
- source: US5563729A
- example: Embodiment 8, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 295.564
- half_field_deg: 38
- wavelength_um: 0.78
- reading: AI

## Description

A single plastic lens that scans the beam of a laser printer over the drum, by Minolta. The light on
the turning mirror already runs together, so the lens can be weak and thin. Toric surfaces give it a
different power across the scan line: there it images the mirror facet onto the drum, so that a
tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 780 nm, the wavelength of the laser.
- The curvature across the scan line changes along it: 1/r(y) = 1/r + 2 D2 y² + 2 D4 y⁴, with y
  along the scan line and r the value in the radius cell. D2 and D4 are a22 and a24 of the patent,
  the coefficients of y² z² and y⁴ z².

## System

- Object at a distance of -226.183 from surface 1.
- Stop: 70 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 38 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 250, x: 26.9 | 30 | 1.5722 |  |
| 2 | sphere | -500 | 108.36 | air |  |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

Change of the curvature across the scan line:

| surface | D2 | D4 |
|---|---|---|
| 1 | -3.35e-06 | 3.6e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 295.564 | mm | 1.18 | printed | data of Embodiment 8, in text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 108.36 | mm | 5.42 | printed | embodiment 8, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The terms belong to surface 1: the radii of the next table start at 26.9. a22: the patent prints
  3.35e-6; with the formula here it needs a minus sign to give the printed radii (26.9 on the axis,
  42.8 at 38 degrees).
- The light on the turning mirror runs together towards a point 296.183 mm behind the mirror, so the
  object distance is negative.
- Check from 0 to 38 degrees: along the scan line the focus stays within 4.8 mm of the drum. Across
  it the magnification from the mirror to the drum is between 1.36 and 1.79, and the focus lies
  between -3.1 and +3.6 mm from the drum if the line focus stands exactly on the turning point of
  the light.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -1.79: the
  image lies 108.6 mm behind the lens, the drum 108.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
