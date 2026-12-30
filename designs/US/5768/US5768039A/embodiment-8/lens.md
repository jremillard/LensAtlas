# Eyepiece of a headset with two half mirrors, 10 mm, 70 degrees

- lens: US5768039A/embodiment-8
- source: US5768039A
- example: Eighth Embodiment
- type: eyepiece
- elements: 2
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.0
- f_number: 2.5
- half_field_deg: 35.0
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus: two lenses close together. Two curved half
mirrors fold the light: it goes through the first, is reflected at the second, then at the first,
and leaves through the second. That makes the lens very short. The table runs from the eye to the
display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image: surface 10, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 8.255 | air | stop, pupil of the eye |
| 2 | sphere | infinity | 2.813 | 1.5163 / 64.1 |  |
| 3 | sphere | -22.168 | 0.355 | air |  |
| 4 | sphere | -19.6995 | 5.058 | 1.5163 / 64.1 |  |
| 5 | sphere | -18.7996 | -5.058 | mirror | half mirror |
| 6 | sphere | -19.6995 | -0.355 | air |  |
| 7 | sphere | -22.168 | 0.355 | mirror | half mirror |
| 8 | sphere | -19.6995 | 5.058 | 1.5163 / 64.1 |  |
| 9 | sphere | -18.7996 | 0.52 | air |  |
| 10 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | text of the embodiment |
| bf | distance of the display from the last surface | object at infinity | 0.52 | mm | 0.004 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Each pass through a half mirror or a reflection there keeps at most half of the light.
- The table was read by an AI from the text of the patent and traced before it was taken.
