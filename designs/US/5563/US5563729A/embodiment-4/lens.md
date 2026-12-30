# Laser scanning lens, 1 element, 370.5 mm

- lens: US5563729A/embodiment-4
- source: US5563729A
- example: Embodiment 4, in text.md
- type: laser scanning lens
- elements: 1
- surfaces: sphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 370.5
- half_field_deg: 28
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

- Object at a distance of -228.8 from surface 1.
- Stop: 130 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 28 degrees.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 330 | 20 | 1.5722 |  |
| 2 | toroid | y: -580, x: -43.5 | 130 | air |  |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

Change of the curvature across the scan line:

| surface | D2 | D4 |
|---|---|---|
| 2 | 2.7e-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 370.5 | mm | 1.48 | printed | data of Embodiment 4, in text.md |
| bf | distance from the last surface to the drum, taken as the paraxial image along the scan line |  | 130 | mm | 1.56 | printed | embodiment 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent does not print the half field; 30 and 28 degrees are the ends of its tables of the
  radii.
- The light on the turning mirror runs together towards a point 358.8 mm behind the mirror, so the
  object distance is negative.
- Check from 0 to 28 degrees: along the scan line the focus stays within 1.6 mm of the drum. Across
  it the magnification from the mirror to the drum is between 0.87 and 0.94, and the focus lies
  between -1.3 and +1.3 mm from the drum if the line focus stands exactly on the turning point of
  the light.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.939:
  the image lies 131.3 mm behind the lens, the drum 130.0 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
