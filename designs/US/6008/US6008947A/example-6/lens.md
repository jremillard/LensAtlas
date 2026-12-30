# Concentric eyepiece with two half-transparent mirrors, 90° field, 40 mm, f/6.7

- lens: US6008947A/example-6
- source: US6008947A
- example: Example 6 in text.md
- type: eyepiece, mirrors and lenses
- elements: 2
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 6.7
- half_field_deg: 45.0
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for a head-worn display, or a camera lens with the stop in front, by Olympus. The light
goes twice through a thick curved lens whose two faces are half-transparent mirrors with nearly the
same center, near the pupil. That makes a short system with a wide field and a flat picture. A
further lens stands on the image side.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 6.
- Half field: 45 degrees.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.053 | air | stop, pupil or eye |
| 2 | sphere | -53.8255 | 18.051 | 1.5421 / 53.2 |  |
| 3 | sphere | -55.3799 | -18.051 | mirror | half-transparent mirror, first reflection |
| 4 | sphere | -53.8255 | 18.051 | mirror | half-transparent mirror, second pass |
| 5 | sphere | -55.3799 | 0.1 | air |  |
| 6 | sphere | -93.2945 | 6.473 | 1.487 / 70.4 |  |
| 7 | sphere | -80.7336 | 5.13 | air |  |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number. A mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 40 | mm | 0.1 | printed | text and Example 6 in text.md |
| bf | paraxial focus from the last surface |  | 5.13 | mm | 0.05 | printed | Example 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is traced from the pupil to the display, against the light of the real eyepiece.
- Surfaces with the word mirror are the faces of the thick lens that reflect; the light passes the
  lens three times.
- Half of the light is lost at every half-transparent face.
- The table was read by an AI from the text of the patent and traced before it was taken.
