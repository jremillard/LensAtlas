# Laser scanning lens, 1 element, 397.5 mm

- lens: US5563729A/embodiment-3
- source: US5563729A
- example: Embodiment 3, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 397.5
- half_field_deg: 24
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

- Object at a distance of -273.8 from surface 1.
- Stop: 175 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 24 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 400 | 15 | 1.5722 |  |
| 2 | toroid | y: -520, x: -54.3 | 155 | air |  |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

Change of the curvature across the scan line:

| surface | D2 | D4 |
|---|---|---|
| 2 | 1.4e-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 397.5 | mm | 1.59 | printed | data of Embodiment 3, in text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 155 | mm | 1.86 | printed | embodiment 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The light on the turning mirror runs together towards a point 448.8 mm behind the mirror, so the
  object distance is negative.
- Check from 0 to 24 degrees: along the scan line the focus stays within 0.6 mm of the drum. Across
  it the magnification from the mirror to the drum is between 0.81 and 0.85, and the focus lies
  between -0.9 and +0.7 mm from the drum if the line focus stands exactly on the turning point of
  the light.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.855:
  the image lies 155.7 mm behind the lens, the drum 155.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
