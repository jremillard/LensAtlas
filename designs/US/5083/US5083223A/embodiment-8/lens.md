# Endoscope objective in front of a fiber bundle, 120 degrees

- lens: US5083223A/embodiment-8
- source: US5083223A
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.006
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
| 1 | infinity | 0.7675 | 1.88300 / 40.78 |  |
| 2 | infinity | 1.4845 | 1.88300 / 40.78 | stop, cemented |
| 3 | -1.1544 | 0.7019 | air | asphere |
| 4 | 1.7406 | 0.9638 | 1.88300 / 40.78 | asphere |
| 5 | infinity | 0 | air | end face of the fiber bundle |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.5198E-02 | 3.1605E-02 | 5.024E-02 |
| 4 | 0 | -6.3804E-02 | 2.5671E-03 | -6.5556E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.01 | printed | header of the embodiment |
| h | image height | half field 60 degrees | 1.1424 | mm | 0.0114 | printed | IH in the header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is scaled to the focal length 1.
- The image lies on the last glass surface. The table of the patent ends there, and the paraxial
  image of the object at 20 falls there within 0.01 (calculated).
- Corrected misprint: E_3 is printed as -0.015198 x 10^-1. With -0.15198 x 10^-1, the usual way to
  write such a number, the image height at 60 degrees is the printed 1.1424; as printed it would be
  1.163.
- The table was read by an AI from the text of the patent and traced before it was taken.
