# Headset eyepiece with two half-silvered mirrors on thin shells, 10 mm, F/3.0

- lens: US5659430A/example-10
- source: US5659430A
- example: Example 10, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.0
- f_number: 3.0
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a display worn on the head, by Olympus. Two thin curved shells of glass or plastic
stand behind a flat cover glass. The light passes the first shell, is reflected at the second one,
is reflected again at the first one and leaves through the second one to the display. Both shells
are curved around a point near the pupil, so a field of 70 degrees stays sharp. The table runs from
the pupil of the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 5.975 | air | stop |
| 2 | sphere | infinity | 0.337 | 1.5163 / 64.1 | cover glass |
| 3 | sphere | infinity | 1.66 | air |  |
| 4 | sphere | -12.2885 | 0.168 | 1.5163 / 64.1 |  |
| 5 | sphere | -12.2885 | 3.583 | air |  |
| 6 | sphere | -12.5161 | 0.168 | 1.5163 / 64.1 |  |
| 7 | sphere | -12.5161 | -0.168 | mirror | half-silvered |
| 8 | sphere | -12.5161 | -3.583 | air |  |
| 9 | sphere | -12.2885 | -0.168 | 1.5163 / 64.1 |  |
| 10 | sphere | -12.2885 | 0.168 | mirror | half-silvered |
| 11 | sphere | -12.2885 | 3.583 | air |  |
| 12 | sphere | -12.5161 | 0.168 | 1.5163 / 64.1 |  |
| 13 | sphere | -12.5161 | 0.033 | air |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.05 | printed | text |
| bf | paraxial image from the last surface |  | 0.033 | mm | 0.01 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Order of the light: the table lists the surfaces in the order in which the light meets them, so
  the shells appear again.
- Field: the patent prints the angle of view of 70 degrees, so the half field is 35 degrees.
- Examples 1 to 9 of this patent are the embodiments 1 to 9 of US5517366A.
- The table was read by an AI from the text of the patent and traced before it was taken.
