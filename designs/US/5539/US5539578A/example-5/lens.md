# Head-mounted display eyepiece, half mirror at 38.5 degrees, 42.7 mm

- lens: US5539578A/example-5
- source: US5539578A
- example: Example 5 in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 42.74
- wavelength_um: 0.5876
- reading: AI

## Description

Optics for a display worn on the head, by Olympus. A half mirror and a concave mirror in air. The
focal length is 42.7 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Field: not given in the text.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 35.3 | air | stop, pupil of the eye |
| 2 | sphere | infinity | 14.17219 | air | half mirror, reflects here, drawn straight |
| 3 | sphere | -85.48059 | -43.835912 | mirror | mirror, to the display |
| 4 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance of the display from the last surface |  | 43.835912 | mm | 1.16 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the eye to the display. The path is drawn straight at the half mirror.
  Its angle (between its normal and the axis of the display) is 38.5 degrees; a flat mirror does not
  change the image on the axis.
- The display stands +1.10 mm from the paraxial focus (42.74 mm behind the last surface). The lens
  "Prior art 1" of the same patent, which has nearly the same powers, has nearly the same shift, so
  it is meant.
- The patent tilts the half mirror by less than 45 degrees, so that the display stays clear of the
  head. That is its invention; the lens "Prior art 1" is the same thing at 45 degrees.
- Focal length and field are not printed; the focal length is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
