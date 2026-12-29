# Wide lens with two half-silvered mirrors, usable as eyepiece or camera lens, 10 mm, F/3

- lens: US5517366A/embodiment-4
- source: US5517366A
- example: Fourth Embodiment, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.0
- f_number: 3.0
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with two curved half-silvered mirrors that have nearly the same center, by Olympus, from the
patent "Concentric optical system". It is a single meniscus lens with half-silvered mirrors on both
sides. The light crosses the glass three times. The center of the curves is near the pupil, so a
wide field stays sharp. It is meant as an eyepiece for a display worn on the head and also as a
camera lens. The table runs from the pupil to the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 13.127 | air | stop |
| 2 | sphere | -11.2445 | 5.633 | 1.5163 / 64.1 |  |
| 3 | sphere | -14.0354 | -5.633 | mirror |  |
| 4 | sphere | -11.2445 | 5.633 | mirror |  |
| 5 | sphere | -14.0354 | 0.348 | air |  |
| 6 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.03 | printed | text |
| bf | paraxial image from the last surface |  | 0.348 | mm | 0.01 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Order of the light: the table lists the surfaces in the order in which the light meets them, so
  the mirrors appear again as surfaces that light goes through.
- Field: the patent prints the angle of view of 45 degrees, so the half field is 22.5 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
