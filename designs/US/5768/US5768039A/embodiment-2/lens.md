# Eyepiece of a headset with two half mirrors, 10 mm, 60 degrees

- lens: US5768039A/embodiment-2
- source: US5768039A
- example: Second Embodiment
- type: eyepiece
- elements: 1
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.0
- f_number: 1.5
- half_field_deg: 30.0
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus: one meniscus lens. Two curved half mirrors
fold the light: it goes through the first, is reflected at the second, then at the first, and leaves
through the second. That makes the lens very short. The table runs from the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10.13 | air | stop, pupil of the eye |
| 2 | sphere | -13.6165 | 5.239 | 1.5163 / 64.1 |  |
| 3 | sphere | -14.6357 | -5.239 | mirror | half mirror |
| 4 | sphere | -13.6165 | 5.239 | mirror | half mirror |
| 5 | sphere | -14.6357 | 1.216 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | text of the embodiment |
| bf | distance of the display from the last surface | object at infinity | 1.216 | mm | 0.0049 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Each pass through a half mirror or a reflection there keeps at most half of the light.
- The table was read by an AI from the text of the patent and traced before it was taken.
