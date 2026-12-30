# Endoscope objective in front of a fiber bundle, 120 degrees

- lens: US5083223A/embodiment-11
- source: US5083223A
- example: Embodiment 11, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.701
- half_field_deg: 60.0
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny wide-angle objective for the tip of an endoscope, by Olympus. A cover glass and a
plano-convex lens are cemented with the stop between them, and a second plano-convex lens sits on
the end of the fiber bundle. The light enters the fibers nearly straight. Aspheric surfaces keep the
light straight up to the edge.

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
| 1 | infinity | 0.5252 | 1.51633 / 64.15 |  |
| 2 | infinity | 1.5336 | 1.88300 / 40.78 | stop, cemented |
| 3 | -0.957 | 0.7705 | air | asphere |
| 4 | 3.3154 | 0.6371 | 1.88300 / 40.78 |  |
| 5 | infinity | 0 | air | end face of the fiber bundle |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -0.6969 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | header of the embodiment |
| h | image height | half field 60 degrees | 1.0679 | mm | 0.0107 | printed | IH in the header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is scaled to the focal length 1.
- The image lies on the last glass surface. The table of the patent ends there, and the paraxial
  image of the object at 20 falls there within 0.01 (calculated).
- P in the patent is the usual 1+K: P = 0.3031 gives K = -0.6969.
- The table was read by an AI from the text of the patent and traced before it was taken.
