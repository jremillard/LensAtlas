# Wide lens with two half-silvered mirrors, usable as eyepiece or camera lens, 10 mm, F/2

- lens: US5517366A/embodiment-3
- source: US5517366A
- example: Third Embodiment, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.0
- f_number: 2.0
- half_field_deg: 30.0
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with two curved half-silvered mirrors that have nearly the same center, by Olympus, from the
patent "Concentric optical system". A single meniscus lens with two half-silvered mirrors, and a
thin aspheric lens near the picture that takes away the distortion. The center of the curves is near
the pupil, so a wide field stays sharp. It is meant as an eyepiece for a display worn on the head
and also as a camera lens. The table runs from the pupil to the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image: surface 8, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 11.423 | air | stop |
| 2 | sphere | -14.4225 | 4.817 | 1.5163 / 64.1 |  |
| 3 | sphere | -14.9832 | -4.817 | mirror |  |
| 4 | sphere | -14.4225 | 4.817 | mirror |  |
| 5 | sphere | -14.9832 | 0.046 | air |  |
| 6 | even asphere | 12.5539 | 0.914 | 1.5163 / 64.1 |  |
| 7 | sphere | 110.7802 | 1.857 | air |  |
| 8 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | 0 | -3.52385E-04 | -2.13608E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.03 | printed | text |
| bf | paraxial image from the last surface |  | 1.857 | mm | 0.01 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Order of the light: the table lists the surfaces in the order in which the light meets them, so
  the mirrors appear again as surfaces that light goes through.
- Asphere of surface 6: the text of the patent has "B = -0.213608 C = 0 x 10^-5". The power of ten
  stands behind the wrong term there, so B is -0.213608 x 10^-5. Without the power of ten the lens
  would not make a picture.
- Field: the patent prints the angle of view of 60 degrees, so the half field is 30 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
