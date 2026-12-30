# Endoscope objective in front of a fiber bundle, 120 degrees

- lens: US5083223A/embodiment-6
- source: US5083223A
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.335
- half_field_deg: 60.0
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny wide-angle objective for the tip of an endoscope, by Olympus. A cover glass and a
plano-convex lens are cemented with the stop between them, and a second plano-convex lens sits on
the end of the fiber bundle. The light enters the fibers nearly straight. The curved surface of the
second lens is aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image: surface 5, plane. It is the end of the fiber bundle, cemented to the last lens.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8675 | 1.88300 / 40.78 |  |
| 2 | infinity | 1.3523 | 1.88300 / 40.78 | stop, cemented |
| 3 | -1.3523 | 0.5315 | air |  |
| 4 | 0.9727 | 1.065 | 1.51633 / 64.15 | asphere |
| 5 | infinity | 0 | air | end face of the fiber bundle |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | -2.2993 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | header of the embodiment |
| h | image height | half field 60 degrees | 1.2913 | mm | 0.0129 | printed | IH in the header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is scaled to the focal length 1.
- The image lies on the last glass surface. The table of the patent ends there, and the paraxial
  image of the object at 20 falls there within 0.01 (calculated).
- P in the patent is the usual 1+K: P = -1.2993 gives K = -2.2993.
- The table was read by an AI from the text of the patent and traced before it was taken.
